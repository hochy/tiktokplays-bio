#!/usr/bin/env python3
"""
Master TikTok Shop Ad Generator: Kling AI + 4K Office Footage Hybrid (Extended Cut)
Features:
- Scene 1 (0.00-5.34s): 4K Supersampled Office Meeting Hook
- Scene 2 (5.34-8.13s): Kling AI Real Motion Video (hand sliding journal onto boardroom table)
- Scene 3 (8.13-12.26s): Kling AI Extended Macro Shot (hands release, legible debossed gold text in full focus!)
- Scene 4-6 (12.26-30.97s): 1600x1600 Master Product Cards (Bamboo, Vintage Brown, Gift Box)
- Scene 7 (30.97-34.69s): TikTok Shop Exclusive Orange Cart CTA with animated bouncing arrow
- Audio: ElevenLabs Natasha (Valley girl / Sassy)
- Subtitles: Word-synced ASS captions burned in with zero visual overlap
- Broadcast specs: 12 Mbps, CRF 15, Rec.709 color space
"""

import sys
import shutil
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import av

WORKSPACE = Path("/home/jeremy/Documents/antigravity/keen-rutherford")
ASSETS_DIR = WORKSPACE / "assets/fistfight_journal"
BG_4K = ASSETS_DIR / "bg_office_4k_vertical.mp4"
KLING_SRC = Path("/home/jeremy/PhoneShare/20261108_110517072.mp4")
AUDIO_PATH = ASSETS_DIR / "voiceover_natasha.mp3"
ASS_PATH = ASSETS_DIR / "captions_natasha.ass"

OUTPUT_LOCAL = WORKSPACE / "uploads/fistfight_journal_ad_kling_master.mp4"
OUTPUT_PHONE = Path("/home/jeremy/PhoneShare/fistfight_journal_ad_kling_master.mp4")
FONT_PATH = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

# Natasha Timed Scenes (Total: 34.69s)
SCENES = [
    {
        "num": 1,
        "duration": 5.34,
        "bg_type": "4k_office",
        "show_card": False,
        "badge": "CORPORATE SURVIVAL GEAR",
        "badge_color": (255, 44, 85),
        "title": "COULD THIS HAVE BEEN AN EMAIL?",
        "sub": "Or a full-blown boardroom brawl?"
    },
    {
        "num": 2,
        "duration": 2.79,
        "bg_type": "4k_office",
        "show_card": True,
        "card_type": "kling_s2",
        "badge": "SLIDE ONTO THE TABLE",
        "badge_color": (255, 140, 0),
        "title": "SILENT BOARDROOM PROTEST",
        "sub": "Let The Notebook Do The Talking"
    },
    {
        "num": 3,
        "duration": 4.13,
        "bg_type": "4k_office",
        "show_card": True,
        "card_type": "kling_s3",
        "badge": "PREMIUM VEGAN LEATHER",
        "badge_color": (0, 180, 255),
        "title": '"THIS MEETING COULD HAVE BEEN A FISTFIGHT"',
        "sub": "Debossed Gold Foil • Ultra-Durable Finish"
    },
    {
        "num": 4,
        "duration": 6.19,
        "bg_type": "4k_office",
        "show_card": True,
        "card_type": "image",
        "img": "journal_1600_12.png", # Bamboo Wood Master
        "badge": "LASER-ENGRAVED DESIGN",
        "badge_color": (160, 60, 255),
        "title": "CUSTOM PERSONALIZATION",
        "sub": "Add Your Coworker's Name At The Bottom"
    },
    {
        "num": 5,
        "duration": 7.11,
        "bg_type": "4k_office",
        "show_card": True,
        "card_type": "image",
        "img": "journal_1600_21.png", # Vintage Brown Master
        "badge": "DAILY PRODUCTIVITY",
        "badge_color": (0, 210, 160),
        "title": "112 LINED PAGES",
        "sub": "Durable 80g Paper • Satin Bookmark"
    },
    {
        "num": 6,
        "duration": 5.41,
        "bg_type": "4k_office",
        "show_card": True,
        "card_type": "image",
        "img": "journal_1600_01.png", # Black Gold / Gift Box Master
        "badge": "THE ULTIMATE GAG GIFT",
        "badge_color": (255, 44, 85),
        "title": "INCLUDES SLEEK GIFT BOX",
        "sub": "Perfect For Coworkers, Bosses & Holidays"
    },
    {
        "num": 7,
        "duration": 3.72,
        "bg_type": "4k_office",
        "show_card": True,
        "card_type": "image",
        "img": "journal_1600_05.png", # Cognac Brown Master
        "badge": "TIKTOK SHOP EXCLUSIVE",
        "badge_color": (255, 107, 0),
        "title": "PICK YOUR STYLE BELOW",
        "sub": "Limited Stock On TikTok Shop",
        "cta": True
    }
]

def render_frame_overlay(base_bg, scene, frame_idx, num_frames, kling_frames):
    w, h = 1080, 1920
    frame = base_bg.convert("RGBA")
    draw = ImageDraw.Draw(frame)

    font_header = ImageFont.truetype(FONT_PATH, 32)
    font_title = ImageFont.truetype(FONT_PATH, 36)
    font_sub = ImageFont.truetype(FONT_PATH, 26)
    font_cta = ImageFont.truetype(FONT_PATH, 34)

    # Top gradient vignette
    top_vignette = Image.new("RGBA", (w, 360), (0, 0, 0, 0))
    vig_draw = ImageDraw.Draw(top_vignette)
    for y in range(360):
        alpha = int(145 * (1.0 - y / 360.0))
        vig_draw.line([(0, y), (w, y)], fill=(0, 0, 0, alpha))
    frame.alpha_composite(top_vignette, (0, 0))

    # Top Badge
    badge_text = scene["badge"]
    bbox = font_header.getbbox(badge_text)
    bw = bbox[2] - bbox[0] + 60
    bh = 54
    bx = (w - bw) // 2
    by = 120
    draw.rounded_rectangle([(bx, by), (bx + bw, by + bh)], radius=27, fill=scene["badge_color"] + (245,))
    draw.text((w // 2, by + bh // 2), badge_text, font=font_header, fill=(255, 255, 255), anchor="mm")

    if scene.get("show_card"):
        card_w, card_h = 920, 760
        card_x = (w - card_w) // 2
        card_y = 230

        # Drop shadow
        shadow = Image.new("RGBA", (card_w + 40, card_h + 40), (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rounded_rectangle([(20, 20), (card_w + 20, card_h + 20)], radius=32, fill=(0, 0, 0, 200))
        shadow = shadow.filter(ImageFilter.GaussianBlur(18))
        frame.alpha_composite(shadow, (card_x - 20, card_y - 20))

        # Card content
        card_mask = Image.new("L", (card_w, card_h), 0)
        ImageDraw.Draw(card_mask).rounded_rectangle([(0, 0), (card_w, card_h)], radius=28, fill=255)

        card_bg = Image.new("RGBA", (card_w, card_h), (25, 28, 36, 255))

        if scene["card_type"] == "kling_s2":
            # Scene 2: Hand sliding onto table (frames 0 to 75 of Kling video)
            k_idx = int(frame_idx * (75.0 / max(1, num_frames - 1)))
            k_idx = max(0, min(k_idx, len(kling_frames) - 1))
            kling_card = kling_frames[k_idx]
            card_bg.paste(kling_card, (0, 0))

        elif scene["card_type"] == "kling_s3":
            # Scene 3: Hand releases, holding on macro debossed gold text (frames 75 to 120)
            progress = frame_idx / max(1, num_frames - 1)
            k_idx = int(75 + progress * (len(kling_frames) - 1 - 75))
            k_idx = max(0, min(k_idx, len(kling_frames) - 1))
            kling_card = kling_frames[k_idx]
            card_bg.paste(kling_card, (0, 0))

        else: # Image card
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
            card_bg.paste(prod_crop, (0, 0), prod_crop if prod_crop.mode == "RGBA" else None)

        frame.paste(card_bg, (card_x, card_y), card_mask)

        # Card glowing outline
        draw.rounded_rectangle([(card_x, card_y), (card_x + card_w, card_y + card_h)], radius=28, outline=scene["badge_color"] + (230,), width=4)

        # Spec Pill
        pill_y = card_y + card_h + 25
        pill_h = 100
        pill_w = 920
        pill_x = (w - pill_w) // 2
        draw.rounded_rectangle([(pill_x, pill_y), (pill_x + pill_w, pill_y + pill_h)], radius=24, fill=(18, 20, 28, 235), outline=(255, 255, 255, 110), width=2)
        draw.text((w // 2, pill_y + 34), scene["title"], font=font_title, fill=(255, 255, 255), anchor="mm")
        draw.text((w // 2, pill_y + 74), scene["sub"], font=font_sub, fill=(0, 229, 255) if scene.get("badge_color") == (0, 180, 255) else (255, 200, 50), anchor="mm")

    elif scene["num"] == 1:
        # Full-Screen Hook Callout Box
        box_w, box_h = 940, 220
        box_x = (w - box_w) // 2
        box_y = 520
        draw.rounded_rectangle([(box_x, box_y), (box_x + box_w, box_y + box_h)], radius=28, fill=(15, 18, 26, 235), outline=(255, 44, 85, 240), width=4)
        draw.text((w // 2, box_y + 65), scene["title"], font=ImageFont.truetype(FONT_PATH, 42), fill=(255, 255, 255), anchor="mm")
        draw.text((w // 2, box_y + 135), scene["sub"], font=ImageFont.truetype(FONT_PATH, 28), fill=(255, 220, 50), anchor="mm")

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

    return frame.convert("RGB").tobytes()

def main():
    fps = 30
    print("Pre-processing Kling AI frames from source...")
    container_kling = av.open(str(KLING_SRC))
    kling_raw_frames = [frame.to_image() for frame in container_kling.decode(video=0)]
    print(f"Decoded {len(kling_raw_frames)} source Kling AI frames.")

    # Pre-crop and resize each Kling frame to card dimensions (920x760)
    # Centered around debossed text (x: 260 to 980, width 720, height 720)
    kling_card_frames = []
    for kf in kling_raw_frames:
        cropped = kf.crop((260, 0, 980, 720))
        resized = cropped.resize((920, 760), Image.Resampling.LANCZOS)
        kling_card_frames.append(resized)
    print("Prepared Kling AI card animation sequence.")

    # Generator for 4K video frames (loops if needed)
    def get_4k_frame_gen():
        while True:
            c = av.open(str(BG_4K))
            for frame in c.decode(video=0):
                yield frame.to_image()

    gen_4k = get_4k_frame_gen()

    print("Spawning Ultra-HD FFmpeg pipeline...")
    ffmpeg_cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo",
        "-pix_fmt", "rgb24",
        "-s", "1080x1920",
        "-r", str(fps),
        "-i", "-",
        "-i", str(AUDIO_PATH),
        "-filter_complex",
        f"[0:v]ass={ASS_PATH}:fontsdir=/usr/share/fonts/truetype/liberation[vout]",
        "-map", "[vout]",
        "-map", "1:a",
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "15",
        "-b:v", "12M",
        "-maxrate", "16M",
        "-bufsize", "24M",
        "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709",
        "-color_trc", "bt709",
        "-colorspace", "bt709",
        "-r", str(fps),
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        str(OUTPUT_LOCAL)
    ]

    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)

    total_frames = 0
    try:
        for scene in SCENES:
            num_frames = int(round(scene["duration"] * fps))
            for frame_idx in range(num_frames):
                base_bg = next(gen_4k)
                raw_rgb = render_frame_overlay(base_bg, scene, frame_idx, num_frames, kling_card_frames)
                proc.stdin.write(raw_rgb)
                total_frames += 1
        proc.stdin.close()
    except Exception as e:
        proc.kill()
        raise e

    _, stderr = proc.communicate()
    if proc.returncode != 0:
        print("FFmpeg error:", stderr.decode()[-800:])
        sys.exit(1)

    print(f"\n🎉 Successfully rendered {total_frames} Kling-Hybrid Ultra-HD frames ({total_frames/fps:.2f}s) to: {OUTPUT_LOCAL}")

    try:
        shutil.copy2(OUTPUT_LOCAL, OUTPUT_PHONE)
        print(f"📲 Copied directly to PhoneShare: {OUTPUT_PHONE}")
    except Exception as e:
        print("Note: Could not copy to PhoneShare:", e)

    # Inspect with ffprobe
    probe_cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration,size,bit_rate:stream=width,height,r_frame_rate,codec_name",
        "-of", "json",
        str(OUTPUT_LOCAL)
    ]
    probe_output = subprocess.check_output(probe_cmd).decode()
    print("\nVideo Specs:")
    print(probe_output)

if __name__ == "__main__":
    main()
