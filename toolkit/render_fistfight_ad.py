#!/usr/bin/env python3
"""
TikTok Shop Compliant Video Ad Generator: "This Meeting Could Have Been a Fistfight" Journal
Brand: Sock Demon Supply
Pipeline:
- Real moving conference room video background (100% active optical flow, zero static slideshow)
- High-res product showcase cards (<45% screen real estate)
- Dynamic badges and spec callouts matching PDP
- ElevenLabs voiceover + word-by-word synced ASS subtitles
- Native TikTok Shop Orange Cart CTA
"""

import os
import sys
import json
import shutil
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

WORKSPACE = Path("/home/jeremy/Documents/antigravity/keen-rutherford")
ASSETS_DIR = WORKSPACE / "assets/fistfight_journal"
BG_VIDEO = ASSETS_DIR / "bg_office_vertical.mp4"
AUDIO_PATH = ASSETS_DIR / "voiceover_local.mp3"
ASS_PATH = ASSETS_DIR / "captions_local.ass"

OUTPUT_LOCAL = WORKSPACE / "uploads/fistfight_journal_ad_local.mp4"
OUTPUT_PHONE = Path("/home/jeremy/PhoneShare/fistfight_journal_ad_local.mp4")
FONT_PATH = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

# Total duration: 41.14s (Local Edge-TTS en-US-ChristopherNeural)
SCENES = [
    {
        "num": 1,
        "duration": 6.45,
        "show_product": False,
        "badge": "CORPORATE SURVIVAL GEAR",
        "badge_color": (255, 44, 85), # TikTok Red/Pink
        "title": "COULD THIS HAVE BEEN AN EMAIL?",
        "sub": "Or a full-blown boardroom brawl?"
    },
    {
        "num": 2,
        "duration": 2.98,
        "show_product": True,
        "img": "journal_01.png", # Black Gold
        "badge": "SLIDE ONTO THE TABLE",
        "badge_color": (255, 140, 0),
        "title": "SILENT BOARDROOM PROTEST",
        "sub": "Let the notebook do the talking"
    },
    {
        "num": 3,
        "duration": 4.70,
        "show_product": True,
        "img": "journal_05.png", # Cognac Brown
        "badge": "PREMIUM VEGAN LEATHER",
        "badge_color": (0, 180, 255),
        "title": "VEGAN LEATHER JOURNAL",
        "sub": "Premium Touch • Cruelty-Free Build"
    },
    {
        "num": 4,
        "duration": 7.11,
        "show_product": True,
        "img": "journal_12.png", # Bamboo Wood
        "badge": "LASER-ENGRAVED DESIGN",
        "badge_color": (160, 60, 255),
        "title": "CUSTOM PERSONALIZATION",
        "sub": "Add Your Coworker's Name At The Bottom"
    },
    {
        "num": 5,
        "duration": 8.45,
        "show_product": True,
        "img": "journal_21.png", # Vintage Weathered Brown
        "badge": "DAILY PRODUCTIVITY",
        "badge_color": (0, 210, 160),
        "title": "112 LINED PAGES",
        "sub": "Durable 80g Paper • Satin Bookmark"
    },
    {
        "num": 6,
        "duration": 6.30,
        "show_product": True,
        "img": "journal_01.png", # Black Gold
        "badge": "THE ULTIMATE GAG GIFT",
        "badge_color": (255, 44, 85),
        "title": "INCLUDES SLEEK GIFT BOX",
        "sub": "Perfect For Coworkers, Bosses & Holidays"
    },
    {
        "num": 7,
        "duration": 5.05,
        "show_product": True,
        "img": "journal_05.png", # Cognac Brown
        "badge": "TIKTOK SHOP EXCLUSIVE",
        "badge_color": (255, 107, 0),
        "title": "PICK YOUR STYLE BELOW",
        "sub": "Limited Stock On TikTok Shop",
        "cta": True
    }
]

def render_overlay_frame(scene, frame_idx, num_frames):
    """Renders a single 1080x1920 RGBA overlay frame with badges, card, and animations."""
    w, h = 1080, 1920
    frame = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(frame)

    font_header = ImageFont.truetype(FONT_PATH, 32)
    font_title = ImageFont.truetype(FONT_PATH, 42)
    font_sub = ImageFont.truetype(FONT_PATH, 28)
    font_cta = ImageFont.truetype(FONT_PATH, 34)

    # 1. Subtle top gradient vignette for badge readability
    top_vignette = Image.new("RGBA", (w, 360), (0, 0, 0, 0))
    vig_draw = ImageDraw.Draw(top_vignette)
    for y in range(360):
        alpha = int(140 * (1.0 - y / 360.0))
        vig_draw.line([(0, y), (w, y)], fill=(0, 0, 0, alpha))
    frame.alpha_composite(top_vignette, (0, 0))

    # 2. Top Category Badge
    badge_text = scene["badge"]
    bbox = font_header.getbbox(badge_text)
    bw = bbox[2] - bbox[0] + 60
    bh = 58
    bx = (w - bw) // 2
    by = 130
    draw.rounded_rectangle([(bx, by), (bx + bw, by + bh)], radius=29, fill=scene["badge_color"] + (240,))
    draw.text((w // 2, by + bh // 2), badge_text, font=font_header, fill=(255, 255, 255), anchor="mm")

    # 3. Product Card (Only if show_product is True)
    if scene["show_product"]:
        card_w, card_h = 760, 680
        card_x = (w - card_w) // 2
        card_y = 280

        # Drop shadow behind product card
        shadow = Image.new("RGBA", (card_w + 30, card_h + 30), (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rounded_rectangle([(15, 15), (card_w + 15, card_h + 15)], radius=30, fill=(0, 0, 0, 180))
        shadow = shadow.filter(ImageFilter.GaussianBlur(16))
        frame.alpha_composite(shadow, (card_x - 15, card_y - 10))

        # Load product image
        img_path = ASSETS_DIR / scene["img"]
        prod_img = Image.open(img_path).convert("RGBA")
        
        # Fit inside card with subtle breathing zoom (1.00 -> 1.04)
        progress = frame_idx / max(1, num_frames - 1)
        zoom = 1.00 + 0.04 * progress
        
        target_w = int(card_w * zoom)
        target_h = int(card_h * zoom)
        prod_resized = prod_img.resize((target_w, target_h), Image.Resampling.LANCZOS)
        
        # Crop center to card_w, card_h
        cx = (target_w - card_w) // 2
        cy = (target_h - card_h) // 2
        prod_crop = prod_resized.crop((cx, cy, cx + card_w, cy + card_h))

        # Rounded card mask
        card_mask = Image.new("L", (card_w, card_h), 0)
        ImageDraw.Draw(card_mask).rounded_rectangle([(0, 0), (card_w, card_h)], radius=28, fill=255)

        card_bg = Image.new("RGBA", (card_w, card_h), (25, 28, 36, 255))
        card_bg.paste(prod_crop, (0, 0), prod_crop if prod_crop.mode == "RGBA" else None)
        frame.paste(card_bg, (card_x, card_y), card_mask)

        # Card Border Outline
        draw.rounded_rectangle([(card_x, card_y), (card_x + card_w, card_y + card_h)], radius=28, outline=scene["badge_color"] + (210,), width=4)

        # Spec Pill under product card
        pill_y = card_y + card_h + 30
        pill_h = 110
        pill_w = 880
        pill_x = (w - pill_w) // 2
        draw.rounded_rectangle([(pill_x, pill_y), (pill_x + pill_w, pill_y + pill_h)], radius=24, fill=(18, 20, 28, 230), outline=(255, 255, 255, 100), width=2)
        draw.text((w // 2, pill_y + 36), scene["title"], font=font_title, fill=(255, 255, 255), anchor="mm")
        draw.text((w // 2, pill_y + 80), scene["sub"], font=font_sub, fill=(0, 229, 255), anchor="mm")
    else:
        # Full-Screen Hook Callout Box (Scene 1)
        box_w, box_h = 940, 220
        box_x = (w - box_w) // 2
        box_y = 520
        draw.rounded_rectangle([(box_x, box_y), (box_x + box_w, box_y + box_h)], radius=28, fill=(15, 18, 26, 235), outline=(255, 44, 85, 240), width=4)
        draw.text((w // 2, box_y + 65), scene["title"], font=font_title, fill=(255, 255, 255), anchor="mm")
        draw.text((w // 2, box_y + 135), scene["sub"], font=font_sub, fill=(255, 220, 50), anchor="mm")

    # 4. Orange Cart CTA Callout (Final Scene)
    if scene.get("cta"):
        cta_y = 1520
        cta_w = 740
        cta_h = 84
        cta_x = 40
        draw.rounded_rectangle([(cta_x, cta_y), (cta_x + cta_w, cta_y + cta_h)], radius=22, fill=(255, 107, 0, 245), outline=(255, 255, 255, 240), width=3)
        draw.text((cta_x + cta_w // 2, cta_y + cta_h // 2), "TAP THE ORANGE CART BELOW", font=font_cta, fill=(255, 255, 255), anchor="mm")
        
        # Bouncing arrow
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

def main():
    fps = 30
    print("Step 1: Spawning FFmpeg composite engine...")
    
    # FFmpeg takes:
    # 0: Background moving video (stream looped)
    # 1: Rawvideo RGBA stdin pipe
    # 2: Audio voiceover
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

    print("Step 2: Rendering and piping frames with moving office footage...")
    total_frames = 0
    try:
        for scene in SCENES:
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

    # Copy to PhoneShare if available
    try:
        if OUTPUT_PHONE.parent.exists():
            shutil.copy2(OUTPUT_LOCAL, OUTPUT_PHONE)
            print(f"📲 Copied directly to PhoneShare: {OUTPUT_PHONE}")
    except Exception as e:
        print("Note: Could not copy to PhoneShare:", e)

    # Validate output with ffprobe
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
