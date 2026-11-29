#!/usr/bin/env python3
"""
Generate TikTok Shop video ad using ElevenLabs Natasha (Valley girl / Sassy / Social Media)
Voice ID: ohaDSpQMFmtZ8f59UbVu
Zero brand mentions ("Sock Demon Supply" removed).
Full moving background B-roll + synchronized ASS captions.
"""

import os
import sys
import json
import base64
import shutil
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from elevenlabs.client import ElevenLabs

WORKSPACE = Path("/home/jeremy/Documents/antigravity/keen-rutherford")
ASSETS_DIR = WORKSPACE / "assets/fistfight_journal"
BG_VIDEO = ASSETS_DIR / "bg_office_vertical.mp4"
AUDIO_PATH = ASSETS_DIR / "voiceover_natasha.mp3"
ALIGN_PATH = ASSETS_DIR / "alignment_natasha.json"
ASS_PATH = ASSETS_DIR / "captions_natasha.ass"

OUTPUT_LOCAL = WORKSPACE / "uploads/fistfight_journal_ad_natasha.mp4"
OUTPUT_PHONE = Path("/home/jeremy/PhoneShare/fistfight_journal_ad_natasha.mp4")
FONT_PATH = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

ENV_FILE = WORKSPACE / ".env"
if ENV_FILE.exists():
    for line in ENV_FILE.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip("\"'"))

API_KEY = os.environ.get("ELEVENLABS_API_KEY")
if not API_KEY:
    sys.exit("ERROR: ELEVENLABS_API_KEY not found in .env")

VOICE_ID = "ohaDSpQMFmtZ8f59UbVu" # Natasha - Valley girl (sassy social media)

SCRIPT_TEXT = (
    "Next time someone schedules a one-hour meeting that should have been a thirty-second email, do not say a word. "
    "Just slide this onto the conference table. "
    "This is the 'This Meeting Could Have Been a Fistfight' vegan leather journal. "
    "It is laser-engraved with bold high-contrast lettering, and you can even personalize it with your coworker's name at the bottom. "
    "Inside, you get one hundred and twelve lined pages with a satin ribbon bookmark, all in a compact size that fits right in your work bag. "
    "It even arrives packaged in a sleek black gift box, making it the ultimate coworker gag gift. "
    "Tap the orange cart below to pick your leather style before your next status call."
)

def sec_to_ass(s):
    h = int(s // 3600)
    m = int((s % 3600) // 60)
    sec = s % 60
    return f"{h}:{m:02d}:{sec:05.2f}"

def synthesize():
    print(f"Synthesizing voiceover with ElevenLabs Natasha ({VOICE_ID})...")
    client = ElevenLabs(api_key=API_KEY)
    resp = client.text_to_speech.convert_with_timestamps(
        voice_id=VOICE_ID,
        text=SCRIPT_TEXT,
        model_id="eleven_multilingual_v2",
        voice_settings={
            "stability": 0.40,
            "similarity_boost": 0.85,
            "style": 0.30,
            "use_speaker_boost": True
        }
    )

    audio_bytes = base64.b64decode(resp.audio_base_64)
    AUDIO_PATH.write_bytes(audio_bytes)
    print(f"Saved audio: {AUDIO_PATH} ({len(audio_bytes)} bytes)")

    alignment_data = {
        "text": SCRIPT_TEXT,
        "alignment": resp.alignment.model_dump() if hasattr(resp.alignment, "model_dump") else resp.alignment.__dict__
    }
    ALIGN_PATH.write_text(json.dumps(alignment_data, indent=2))
    print(f"Saved alignment timestamps: {ALIGN_PATH}")

    # Generate ASS captions from alignment
    chars = alignment_data["alignment"]["characters"]
    starts = alignment_data["alignment"]["character_start_times_seconds"]
    ends = alignment_data["alignment"]["character_end_times_seconds"]

    words = []
    curr_w = ""
    w_start = None
    w_end = None
    for c, s, e in zip(chars, starts, ends):
        if c == " ":
            if curr_w:
                words.append((curr_w, w_start, w_end))
                curr_w = ""
                w_start = None
        else:
            if w_start is None:
                w_start = s
            curr_w += c
            w_end = e
    if curr_w:
        words.append((curr_w, w_start, w_end))

    # Chunk into 2-3 words
    chunks = []
    curr = []
    for item in words:
        w, s, e = item
        curr.append(item)
        if len(curr) >= 3 or w.endswith((".", "!", "?", ",")):
            chunks.append(curr)
            curr = []
    if curr:
        chunks.append(curr)

    lines = [
        "[Script Info]",
        "Title: Natasha Fistfight Journal Captions",
        "ScriptType: v4.00+",
        "WrapStyle: 0",
        "ScaledBorderAndShadow: yes",
        "YCbCr Matrix: TV.601",
        "PlayResX: 1080",
        "PlayResY: 1920",
        "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        "Style: DefaultTikTok,Liberation Sans,68,&H00FFFFFF,&H00000000,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,7,4,2,40,40,620,1",
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"
    ]

    for chunk in chunks:
        start_time = chunk[0][1]
        end_time = chunk[-1][2]
        text = " ".join([w[0] for w in chunk]).upper()
        text = " ".join(text.split())
        lines.append(f"Dialogue: 0,{sec_to_ass(start_time)},{sec_to_ass(end_time)},DefaultTikTok,,0,0,0,,{text}")

    ASS_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated {len(chunks)} caption lines in {ASS_PATH}")

    # Calculate scene boundaries
    full_str = "".join(chars)
    markers = [
        ("Next time someone", 1),
        ("Just slide this onto", 2),
        ("This is the 'This Meeting", 3),
        ("It is laser-engraved", 4),
        ("Inside, you get", 5),
        ("It even arrives packaged", 6),
        ("Tap the orange cart", 7),
    ]
    scene_starts = []
    for phrase, num in markers:
        pos = full_str.find(phrase[:12])
        if pos != -1:
            scene_starts.append((num, starts[pos]))
    
    total_dur = ends[-1]
    scenes_timed = []
    for idx, (num, start_sec) in enumerate(scene_starts):
        if idx + 1 < len(scene_starts):
            dur = scene_starts[idx + 1][1] - start_sec
        else:
            dur = total_dur - start_sec
        scenes_timed.append((num, round(dur, 2)))

    print("Calculated Scene Durations for Natasha:", scenes_timed)
    return scenes_timed

def render_overlay_frame(scene, frame_idx, num_frames):
    w, h = 1080, 1920
    frame = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(frame)

    font_header = ImageFont.truetype(FONT_PATH, 32)
    font_title = ImageFont.truetype(FONT_PATH, 42)
    font_sub = ImageFont.truetype(FONT_PATH, 28)
    font_cta = ImageFont.truetype(FONT_PATH, 34)

    # Top vignette
    top_vignette = Image.new("RGBA", (w, 360), (0, 0, 0, 0))
    vig_draw = ImageDraw.Draw(top_vignette)
    for y in range(360):
        alpha = int(140 * (1.0 - y / 360.0))
        vig_draw.line([(0, y), (w, y)], fill=(0, 0, 0, alpha))
    frame.alpha_composite(top_vignette, (0, 0))

    # Badge
    badge_text = scene["badge"]
    bbox = font_header.getbbox(badge_text)
    bw = bbox[2] - bbox[0] + 60
    bh = 58
    bx = (w - bw) // 2
    by = 130
    draw.rounded_rectangle([(bx, by), (bx + bw, by + bh)], radius=29, fill=scene["badge_color"] + (240,))
    draw.text((w // 2, by + bh // 2), badge_text, font=font_header, fill=(255, 255, 255), anchor="mm")

    if scene["show_product"]:
        card_w, card_h = 760, 680
        card_x = (w - card_w) // 2
        card_y = 280

        shadow = Image.new("RGBA", (card_w + 30, card_h + 30), (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rounded_rectangle([(15, 15), (card_w + 15, card_h + 15)], radius=30, fill=(0, 0, 0, 180))
        shadow = shadow.filter(ImageFilter.GaussianBlur(16))
        frame.alpha_composite(shadow, (card_x - 15, card_y - 10))

        img_path = ASSETS_DIR / scene["img"]
        prod_img = Image.open(img_path).convert("RGBA")
        
        progress = frame_idx / max(1, num_frames - 1)
        zoom = 1.00 + 0.04 * progress
        target_w = int(card_w * zoom)
        target_h = int(card_h * zoom)
        prod_resized = prod_img.resize((target_w, target_h), Image.Resampling.LANCZOS)
        
        cx = (target_w - card_w) // 2
        cy = (target_h - card_h) // 2
        prod_crop = prod_resized.crop((cx, cy, cx + card_w, cy + card_h))

        card_mask = Image.new("L", (card_w, card_h), 0)
        ImageDraw.Draw(card_mask).rounded_rectangle([(0, 0), (card_w, card_h)], radius=28, fill=255)

        card_bg = Image.new("RGBA", (card_w, card_h), (25, 28, 36, 255))
        card_bg.paste(prod_crop, (0, 0), prod_crop if prod_crop.mode == "RGBA" else None)
        frame.paste(card_bg, (card_x, card_y), card_mask)

        draw.rounded_rectangle([(card_x, card_y), (card_x + card_w, card_y + card_h)], radius=28, outline=scene["badge_color"] + (210,), width=4)

        pill_y = card_y + card_h + 30
        pill_h = 110
        pill_w = 880
        pill_x = (w - pill_w) // 2
        draw.rounded_rectangle([(pill_x, pill_y), (pill_x + pill_w, pill_y + pill_h)], radius=24, fill=(18, 20, 28, 230), outline=(255, 255, 255, 100), width=2)
        draw.text((w // 2, pill_y + 36), scene["title"], font=font_title, fill=(255, 255, 255), anchor="mm")
        draw.text((w // 2, pill_y + 80), scene["sub"], font=font_sub, fill=(0, 229, 255), anchor="mm")
    else:
        box_w, box_h = 940, 220
        box_x = (w - box_w) // 2
        box_y = 520
        draw.rounded_rectangle([(box_x, box_y), (box_x + box_w, box_y + box_h)], radius=28, fill=(15, 18, 26, 235), outline=(255, 44, 85, 240), width=4)
        draw.text((w // 2, box_y + 65), scene["title"], font=font_title, fill=(255, 255, 255), anchor="mm")
        draw.text((w // 2, box_y + 135), scene["sub"], font=font_sub, fill=(255, 220, 50), anchor="mm")

    if scene.get("cta"):
        cta_y = 1520
        cta_w = 740
        cta_h = 84
        cta_x = 40
        draw.rounded_rectangle([(cta_x, cta_y), (cta_x + cta_w, cta_y + cta_h)], radius=22, fill=(255, 107, 0, 245), outline=(255, 255, 255, 240), width=3)
        draw.text((cta_x + cta_w // 2, cta_y + cta_h // 2), "TAP THE ORANGE CART BELOW", font=font_cta, fill=(255, 255, 255), anchor="mm")
        
        bounce = int(8 * abs((frame_idx % 20) - 10) / 10.0)
        arrow_tip_x = 180
        arrow_tip_y = 1640 + bounce
        arrow_points = [
            (arrow_tip_x, arrow_tip_y),
            (arrow_tip_x - 30, arrow_tip_y - 35),
            (arrow_tip_x - 12, arrow_tip_y - 35),
            (arrow_tip_x - 12, arrow_tip_y - 70),
            (arrow_tip_x + 12, arrow_tip_y - 70),
            (arrow_tip_x + 12, arrow_tip_y - 35),
            (arrow_tip_x + 30, arrow_tip_y - 35),
        ]
        draw.polygon(arrow_points, fill=(255, 215, 0, 255), outline=(0, 0, 0, 220))

    return frame.tobytes()

def render_video(scenes):
    fps = 30
    print("Spawning FFmpeg composite engine for Natasha...")
    ffmpeg_cmd = [
        "ffmpeg", "-y",
        "-stream_loop", "-1",
        "-i", str(BG_VIDEO),
        "-f", "rawvideo",
        "-pix_fmt", "rgba",
        "-s", "1080x1920",
        "-r", str(fps),
        "-i", "-",
        "-i", str(AUDIO_PATH),
        "-filter_complex",
        f"[0:v][1:v]overlay=0:0:shortest=1[vbg];"
        f"[vbg]ass={ASS_PATH}:fontsdir=/usr/share/fonts/truetype/liberation[vout]",
        "-map", "[vout]",
        "-map", "2:a",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        "-r", str(fps),
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        str(OUTPUT_LOCAL)
    ]

    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)

    total_frames = 0
    try:
        for scene in scenes:
            num_frames = int(round(scene["duration"] * fps))
            for frame_idx in range(num_frames):
                raw_rgba = render_overlay_frame(scene, frame_idx, num_frames)
                proc.stdin.write(raw_rgba)
                total_frames += 1
        proc.stdin.close()
    except Exception as e:
        proc.kill()
        raise e

    _, stderr = proc.communicate()
    if proc.returncode != 0:
        print("FFmpeg error:", stderr.decode()[-800:])
        sys.exit(1)

    print(f"\n🎉 Successfully rendered {total_frames} frames ({total_frames/fps:.2f}s) to: {OUTPUT_LOCAL}")

    try:
        if OUTPUT_PHONE.parent.exists():
            shutil.copy2(OUTPUT_LOCAL, OUTPUT_PHONE)
            print(f"📲 Copied directly to PhoneShare: {OUTPUT_PHONE}")
    except Exception as e:
        print("Note: Could not copy to PhoneShare:", e)

def main():
    timed_scenes = synthesize()
    
    # Template metadata
    base_scenes = [
        {
            "num": 1,
            "show_product": False,
            "badge": "CORPORATE SURVIVAL GEAR",
            "badge_color": (255, 44, 85),
            "title": "COULD THIS HAVE BEEN AN EMAIL?",
            "sub": "Or a full-blown boardroom brawl?"
        },
        {
            "num": 2,
            "show_product": True,
            "img": "journal_01.png",
            "badge": "SLIDE ONTO THE TABLE",
            "badge_color": (255, 140, 0),
            "title": "SILENT BOARDROOM PROTEST",
            "sub": "Let the notebook do the talking"
        },
        {
            "num": 3,
            "show_product": True,
            "img": "journal_05.png",
            "badge": "PREMIUM VEGAN LEATHER",
            "badge_color": (0, 180, 255),
            "title": "VEGAN LEATHER JOURNAL",
            "sub": "Premium Touch • Cruelty-Free Build"
        },
        {
            "num": 4,
            "show_product": True,
            "img": "journal_12.png",
            "badge": "LASER-ENGRAVED DESIGN",
            "badge_color": (160, 60, 255),
            "title": "CUSTOM PERSONALIZATION",
            "sub": "Add Your Coworker's Name At The Bottom"
        },
        {
            "num": 5,
            "show_product": True,
            "img": "journal_21.png",
            "badge": "DAILY PRODUCTIVITY",
            "badge_color": (0, 210, 160),
            "title": "112 LINED PAGES",
            "sub": "Durable 80g Paper • Satin Bookmark"
        },
        {
            "num": 6,
            "show_product": True,
            "img": "journal_01.png",
            "badge": "THE ULTIMATE GAG GIFT",
            "badge_color": (255, 44, 85),
            "title": "INCLUDES SLEEK GIFT BOX",
            "sub": "Perfect For Coworkers, Bosses & Holidays"
        },
        {
            "num": 7,
            "show_product": True,
            "img": "journal_05.png",
            "badge": "TIKTOK SHOP EXCLUSIVE",
            "badge_color": (255, 107, 0),
            "title": "PICK YOUR STYLE BELOW",
            "sub": "Limited Stock On TikTok Shop",
            "cta": True
        }
    ]

    for b, (_, dur) in zip(base_scenes, timed_scenes):
        b["duration"] = dur

    render_video(base_scenes)

if __name__ == "__main__":
    main()
