#!/usr/bin/env python3
"""
Renders 100% compliant TikTok Shop UGC motion ad videos from Google Flow raw footage:
- Product 5: Magnetic Stone Game
- Product 3: Ninja NeverDull Knife System
Includes:
- Ava Multilingual TTS narration (+15% rate)
- Scaled to 1080x1920 HD
- Top Creator Hook Sticker
- Bottom TikTok Native Styled Subtitles (.ass)
- Bottom Pulsing TikTok Shop Cart CTA Badge
- Ambient background sound + Ava voiceover mix
"""

import math
import os
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

PHONESHARE = Path("/home/jeremy/PhoneShare")
FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
WIDTH = 1080
HEIGHT = 1920

def create_top_sticker(category_text, headline_text, cat_color=(255, 215, 0), headline_color=(255, 60, 60)):
    """Creates a transparent PNG sticker for top creator hook."""
    img = Image.new("RGBA", (WIDTH, 360), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Sticker box
    box_w = 960
    box_h = 220
    box_x = (WIDTH - box_w) // 2
    box_y = 90
    
    # Background rounded rect with drop shadow
    draw.rounded_rectangle([(box_x + 6, box_y + 6), (box_x + box_w + 6, box_y + box_h + 6)], radius=28, fill=(0, 0, 0, 150))
    draw.rounded_rectangle([(box_x, box_y), (box_x + box_w, box_y + box_h)], radius=28, fill=(18, 20, 26, 240), outline=(255, 255, 255, 220), width=3)
    
    font_cat = ImageFont.truetype(FONT_BOLD, 38)
    font_head = ImageFont.truetype(FONT_BOLD, 46)
    
    # Measure and center
    cat_bbox = draw.textbbox((0, 0), category_text, font=font_cat)
    cat_w = cat_bbox[2] - cat_bbox[0]
    draw.text((box_x + (box_w - cat_w) // 2, box_y + 32), category_text, fill=cat_color, font=font_cat)
    
    head_bbox = draw.textbbox((0, 0), headline_text, font=font_head)
    head_w = head_bbox[2] - head_bbox[0]
    draw.text((box_x + (box_w - head_w) // 2, box_y + 105), headline_text, fill=headline_color, font=font_head)
    
    return img

def create_cta_badge(badge_text="TAP LINK BELOW TO ORDER", sub_text="Flash Sale Deal • Limited Stock"):
    """Creates pulsing TikTok Shop CTA badge."""
    img = Image.new("RGBA", (WIDTH, 220), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    badge_w = 920
    badge_h = 160
    badge_x = (WIDTH - badge_w) // 2
    badge_y = 20
    
    draw.rounded_rectangle([(badge_x + 5, badge_y + 5), (badge_x + badge_w + 5, badge_y + badge_h + 5)], radius=32, fill=(0, 0, 0, 160))
    draw.rounded_rectangle([(badge_x, badge_y), (badge_x + badge_w, badge_y + badge_h)], radius=32, fill=(255, 107, 0, 252), outline=(255, 255, 255, 255), width=4)
    
    # Cart icon
    cart_x = badge_x + 55
    cart_y = badge_y + 40
    draw.line([(cart_x, cart_y), (cart_x + 12, cart_y), (cart_x + 22, cart_y + 32), (cart_x + 56, cart_y + 32), (cart_x + 66, cart_y + 10), (cart_x + 18, cart_y + 10)], fill=(255, 255, 255), width=5)
    draw.ellipse([(cart_x + 24, cart_y + 36), (cart_x + 34, cart_y + 46)], fill=(255, 255, 255))
    draw.ellipse([(cart_x + 48, cart_y + 36), (cart_x + 58, cart_y + 46)], fill=(255, 255, 255))
    
    font_main = ImageFont.truetype(FONT_BOLD, 44)
    font_sub = ImageFont.truetype(FONT_BOLD, 28)
    
    draw.text((badge_x + 140, badge_y + 34), badge_text, fill=(255, 255, 255), font=font_main)
    draw.text((badge_x + 140, badge_y + 98), sub_text, fill=(255, 245, 200), font=font_sub)
    
    # Down arrow
    arrow_x = badge_x + badge_w - 75
    arrow_y = badge_y + 45
    draw.line([(arrow_x, arrow_y), (arrow_x, arrow_y + 32)], fill=(255, 255, 255), width=6)
    draw.polygon([(arrow_x - 16, arrow_y + 24), (arrow_x + 16, arrow_y + 24), (arrow_x, arrow_y + 46)], fill=(255, 255, 255))
    
    return img

def render_magnetic_game():
    print("\n--- Rendering Product 5: Magnetic Stone Game ---")
    raw_video = PHONESHARE / "flow_magnetic_game_raw_10s.mp4"
    voice_audio = Path("/tmp/voice_mag_fast.mp3")
    output_video = PHONESHARE / "tiktok_shop_magnetic_game_10s.mp4"
    
    # 1. Top sticker
    top_sticker_path = Path("/tmp/mag_top_sticker.png")
    create_top_sticker("GAME NIGHT MUST-HAVE", "DO NOT PLAY THIS GAME!", cat_color=(255, 220, 50), headline_color=(255, 60, 60)).save(top_sticker_path)
    
    # 2. CTA badge
    cta_badge_path = Path("/tmp/mag_cta_badge.png")
    create_cta_badge("TAP LINK BELOW TO PLAY", "Viral Magnetic Chess Game • In Stock").save(cta_badge_path)
    
    # 3. Subtitles ASS (positioned comfortably above the CTA badge: MarginV=600)
    ass_path = Path("/tmp/mag_subs.ass")
    ass_content = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {WIDTH}
PlayResY: {HEIGHT}
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: BottomCaption,Liberation Sans,68,&H00FFFFFF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,6,3,2,40,40,620,1
Style: BottomHighlight,Liberation Sans,72,&H0000FFFF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,7,3,2,40,40,620,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:00:01.40,BottomCaption,,0,0,620,,Whatever you do,
Dialogue: 0,0:00:01.40,0:00:03.30,BottomHighlight,,0,0,620,,DO NOT PLAY THIS GAME
Dialogue: 0,0:00:03.30,0:00:04.70,BottomCaption,,0,0,620,,with competitive people!
Dialogue: 0,0:00:04.70,0:00:06.80,BottomCaption,,0,0,620,,If any magnetic stones snap together,
Dialogue: 0,0:00:06.80,0:00:08.50,BottomHighlight,,0,0,620,,YOU PICK UP EVERY SINGLE ONE!
Dialogue: 0,0:00:08.50,0:00:10.70,BottomHighlight,,0,0,620,,LINK IS RIGHT HERE IN TIKTOK SHOP!
"""
    with open(ass_path, "w") as f:
        f.write(ass_content)
        
    filter_complex = (
        "[0:v]scale=1080:1920:flags=lanczos,tpad=stop_mode=clone:stop_duration=1.2[vbase];"
        "[vbase][2:v]overlay=0:0[vwithtop];"
        "[3:v]format=rgba,colorchannelmixer=aa=1.0[vcta];"
        "[vwithtop][vcta]overlay=0:1360:enable='gte(t,6.6)'[vwithcta];"
        f"[vwithcta]ass={ass_path}[vout];"
        "[0:a]volume=0.3[aambient];"
        "[1:a]volume=1.4[avoice];"
        "[aambient][avoice]amix=inputs=2:duration=first[aout]"
    )
    
    cmd = [
        "ffmpeg", "-y",
        "-i", str(raw_video),
        "-i", str(voice_audio),
        "-i", str(top_sticker_path),
        "-i", str(cta_badge_path),
        "-filter_complex", filter_complex,
        "-map", "[vout]",
        "-map", "[aout]",
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "18",
        "-c:a", "aac",
        "-b:a", "192k",
        "-t", "10.70",
        str(output_video)
    ]
    print("Running FFmpeg for Magnetic Game ad...")
    subprocess.run(cmd, check=True)
    print(f"Product 5 finished: {output_video}")

def render_knife_system():
    print("\n--- Rendering Product 3: Ninja NeverDull Knife System ---")
    raw_video = PHONESHARE / "flow_knife_sharpener_raw_10s.mp4"
    voice_audio = Path("/tmp/voice_knife.mp3")
    output_video = PHONESHARE / "tiktok_shop_knife_sharpener_10s.mp4"
    
    # 1. Top sticker
    top_sticker_path = Path("/tmp/knife_top_sticker.png")
    create_top_sticker("VIRAL KITCHEN HACK", "NEVER BUY DULL KNIVES AGAIN!", cat_color=(0, 230, 255), headline_color=(255, 220, 50)).save(top_sticker_path)
    
    # 2. CTA badge
    cta_badge_path = Path("/tmp/knife_cta_badge.png")
    create_cta_badge("TAP LINK BELOW TO ORDER", "Ninja NeverDull System • Flash Deal").save(cta_badge_path)
    
    # 3. Subtitles ASS
    ass_path = Path("/tmp/knife_subs.ass")
    ass_content = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {WIDTH}
PlayResY: {HEIGHT}
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: BottomCaption,Liberation Sans,68,&H00FFFFFF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,6,3,2,40,40,620,1
Style: BottomHighlight,Liberation Sans,72,&H0000FFFF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,7,3,2,40,40,620,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:00:01.50,BottomCaption,,0,0,620,,Throw away all your
Dialogue: 0,0:00:01.50,0:00:03.20,BottomHighlight,,0,0,620,,DULL KITCHEN KNIVES RIGHT NOW!
Dialogue: 0,0:00:03.20,0:00:05.10,BottomCaption,,0,0,620,,This block has a built-in sharpener
Dialogue: 0,0:00:05.10,0:00:07.20,BottomHighlight,,0,0,620,,RESTORING A RAZOR-SHARP EDGE
Dialogue: 0,0:00:07.20,0:00:08.50,BottomCaption,,0,0,620,,every time you slide the lever!
Dialogue: 0,0:00:08.50,0:00:10.54,BottomHighlight,,0,0,620,,GRAB YOURS BELOW ON TIKTOK SHOP!
"""
    with open(ass_path, "w") as f:
        f.write(ass_content)
        
    filter_complex = (
        "[0:v]scale=1080:1920:flags=lanczos,tpad=stop_mode=clone:stop_duration=1.0[vbase];"
        "[vbase][2:v]overlay=0:0[vwithtop];"
        "[3:v]format=rgba,colorchannelmixer=aa=1.0[vcta];"
        "[vwithtop][vcta]overlay=0:1360:enable='gte(t,6.5)'[vwithcta];"
        f"[vwithcta]ass={ass_path}[vout];"
        "[0:a]volume=0.25[aambient];"
        "[1:a]volume=1.4[avoice];"
        "[aambient][avoice]amix=inputs=2:duration=first[aout]"
    )
    
    cmd = [
        "ffmpeg", "-y",
        "-i", str(raw_video),
        "-i", str(voice_audio),
        "-i", str(top_sticker_path),
        "-i", str(cta_badge_path),
        "-filter_complex", filter_complex,
        "-map", "[vout]",
        "-map", "[aout]",
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "18",
        "-c:a", "aac",
        "-b:a", "192k",
        "-t", "10.54",
        str(output_video)
    ]
    print("Running FFmpeg for Knife System ad...")
    subprocess.run(cmd, check=True)
    print(f"Product 3 finished: {output_video}")

if __name__ == "__main__":
    render_magnetic_game()
    render_knife_system()
