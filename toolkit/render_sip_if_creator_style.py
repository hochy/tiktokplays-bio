#!/usr/bin/env python3
"""
Renders TikTok Shop UGC Video matching the EXACT style of @kawaiikoigame:
- Overhead first-person POV shot
- Authentic tabletop setup (whiskey bottle, shot glasses, pink floral decor)
- Creator-style top hook sticker: "FRIENDSGIVING 🥂 DO NOT PLAY THIS GAME 💀"
- Exact hazard-border yellow card
- 10.5s duration
"""

import math
import os
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

WORKSPACE = Path("/home/jeremy/Documents/antigravity/keen-rutherford")
PHONESHARE = Path("/home/jeremy/PhoneShare")
OUTPUT_VIDEO = PHONESHARE / "tiktok_shop_sip_if_creator_style_10s.mp4"

IMG_BOX = Path("/home/jeremy/.gemini/antigravity/brain/0897bcba-1d1b-43be-88af-52ee1c15228d/sip_if_real_box_1794800626107.jpg")
IMG_CARD = Path("/home/jeremy/.gemini/antigravity/brain/0897bcba-1d1b-43be-88af-52ee1c15228d/sip_if_creator_style_1794800881281.jpg")

AUDIO_FILE = Path("/tmp/sip_voice.mp3")
ASS_FILE = Path("/tmp/sip_creator_style.ass")
TEMP_VIDEO = Path("/tmp/sip_creator_raw.mp4")

WIDTH = 1080
HEIGHT = 1920
FPS = 30
DURATION = 10.55
TOTAL_FRAMES = int(DURATION * FPS)
CUT_FRAME = int(3.5 * FPS)

FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

def generate_subtitles():
    """Builds clean, bottom-aligned creator subtitles (TikTok native style)."""
    ass_content = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {WIDTH}
PlayResY: {HEIGHT}
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: BottomCaption,Liberation Sans,66,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,6,3,2,40,40,240,1
Style: BottomHighlight,Liberation Sans,70,&H0000FFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,6,3,2,40,40,240,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:00:01.30,BottomCaption,,0,0,240,,Do not play this drinking game
Dialogue: 0,0:00:01.30,0:00:02.50,BottomCaption,,0,0,240,,unless you want all your...
Dialogue: 0,0:00:02.50,0:00:03.50,BottomHighlight,,0,0,240,,SECRETS EXPOSED!
Dialogue: 0,0:00:03.50,0:00:05.10,BottomCaption,,0,0,240,,Look at this card:
Dialogue: 0,0:00:05.10,0:00:07.00,BottomHighlight,,0,0,240,,"SIP IF YOU STILL HAVE YOUR EX'S LOCATION"
Dialogue: 0,0:00:07.00,0:00:08.00,BottomCaption,,0,0,240,,Or take two shots!
Dialogue: 0,0:00:08.00,0:00:09.30,BottomHighlight,,0,0,240,,LINKED IN TIKTOK SHOP
Dialogue: 0,0:00:09.30,0:00:10.55,BottomHighlight,,0,0,240,,GRAB IT BEFORE IT SELLS OUT!
"""
    ASS_FILE.write_text(ass_content, encoding="utf-8")

def main():
    generate_subtitles()

    img_box_raw = Image.open(IMG_BOX).convert("RGB")
    img_card_raw = Image.open(IMG_CARD).convert("RGB")

    def prepare_base(img):
        iw, ih = img.size
        target_ratio = WIDTH / HEIGHT
        src_ratio = iw / ih

        if src_ratio > target_ratio:
            new_w = int(ih * target_ratio)
            left = (iw - new_w) // 2
            cropped = img.crop((left, 0, left + new_w, ih))
        else:
            new_h = int(iw / target_ratio)
            top = (ih - new_h) // 2
            cropped = img.crop((0, top, iw, top + new_h))

        return cropped.resize((int(WIDTH * 1.15), int(HEIGHT * 1.15)), Image.Resampling.LANCZOS)

    box_oversized = prepare_base(img_box_raw)
    card_oversized = prepare_base(img_card_raw)
    ow, oh = box_oversized.size

    ffmpeg_cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-s", f"{WIDTH}x{HEIGHT}",
        "-pix_fmt", "rgb24",
        "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        str(TEMP_VIDEO)
    ]

    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE)

    try:
        font_sticker_title = ImageFont.truetype(FONT_BOLD, 54)
        font_sticker_sub = ImageFont.truetype(FONT_BOLD, 46)
        font_cta = ImageFont.truetype(FONT_BOLD, 46)
        font_sub = ImageFont.truetype(FONT_BOLD, 30)
    except Exception:
        font_sticker_title = ImageFont.load_default()
        font_sticker_sub = ImageFont.load_default()
        font_cta = ImageFont.load_default()
        font_sub = ImageFont.load_default()

    print(f"Rendering {TOTAL_FRAMES} frames...")
    for frame_idx in range(TOTAL_FRAMES):
        t = frame_idx / FPS

        if frame_idx < CUT_FRAME:
            # Scene 1: Real Yellow Box at party
            progress = frame_idx / CUT_FRAME
            zoom = 1.0 + (progress * 0.05)
            drift_x = math.sin(t * 2.2) * 10
            drift_y = math.cos(t * 1.7) * 7

            crop_w = int(WIDTH * 1.15 / zoom)
            crop_h = int(HEIGHT * 1.15 / zoom)
            cx = (ow // 2) + int(drift_x)
            cy = (oh // 2) + int(drift_y)

            x1 = max(0, min(ow - crop_w, cx - (crop_w // 2)))
            y1 = max(0, min(oh - crop_h, cy - (crop_h // 2)))

            frame = box_oversized.crop((x1, y1, x1 + crop_w, y1 + crop_h))
            frame = frame.resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR)

        else:
            # Scene 2: Creator aesthetic tabletop card POV
            scene2_frames = TOTAL_FRAMES - CUT_FRAME
            p2 = (frame_idx - CUT_FRAME) / scene2_frames
            zoom = 1.01 + (p2 * 0.06)

            drift_x = math.sin(t * 1.9) * 8
            drift_y = math.cos(t * 1.4) * 6

            crop_w = int(WIDTH * 1.15 / zoom)
            crop_h = int(HEIGHT * 1.15 / zoom)
            cx = (ow // 2) + int(drift_x)
            cy = int(oh * 0.50) + int(drift_y)

            x1 = max(0, min(ow - crop_w, cx - (crop_w // 2)))
            y1 = max(0, min(oh - crop_h, cy - (crop_h // 2)))

            frame = card_oversized.crop((x1, y1, x1 + crop_w, y1 + crop_h))
            frame = frame.resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR)

        # Draw Creator Top Sticker (like on @kawaiikoigame viral videos)
        overlay = frame.convert("RGBA")
        draw = ImageDraw.Draw(overlay)

        # Top White Sticker Pill
        sticker_w = 880
        sticker_h = 160
        sticker_x = (WIDTH - sticker_w) // 2
        sticker_y = 180

        # White pill with soft shadow
        shadow = Image.new("RGBA", (sticker_w + 30, sticker_h + 30), (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rounded_rectangle(
            [(15, 15), (sticker_w + 15, sticker_h + 15)],
            radius=30,
            fill=(0, 0, 0, 140)
        )
        overlay.alpha_composite(shadow, (sticker_x - 15, sticker_y - 10))

        draw.rounded_rectangle(
            [(sticker_x, sticker_y), (sticker_x + sticker_w, sticker_y + sticker_h)],
            radius=26,
            fill=(255, 255, 255, 250),
            outline=(230, 230, 230, 255),
            width=2
        )

        draw.text((sticker_x + 95, sticker_y + 24), "FRIENDSGIVING EDITION", fill=(0, 0, 0), font=font_sticker_title)
        draw.text((sticker_x + 130, sticker_y + 90), "DO NOT PLAY THIS GAME", fill=(210, 20, 40), font=font_sticker_sub)

        # Draw TikTok Shop CTA banner at bottom from 7.2s onward
        if t >= 7.2:
            bounce = abs(math.sin((t - 7.2) * 5)) * 10
            badge_y = int(1420 - bounce)
            badge_w = 900
            badge_h = 155
            badge_x = (WIDTH - badge_w) // 2

            draw.rounded_rectangle(
                [(badge_x, badge_y), (badge_x + badge_w, badge_y + badge_h)],
                radius=32,
                fill=(255, 107, 0, 245),
                outline=(255, 255, 255, 255),
                width=4
            )

            # Cart icon
            cart_x = badge_x + 55
            cart_y = badge_y + 35
            draw.line([(cart_x, cart_y), (cart_x + 10, cart_y), (cart_x + 20, cart_y + 28), (cart_x + 52, cart_y + 28), (cart_x + 60, cart_y + 8), (cart_x + 16, cart_y + 8)], fill=(255, 255, 255), width=4)
            draw.ellipse([(cart_x + 22, cart_y + 32), (cart_x + 30, cart_y + 40)], fill=(255, 255, 255))
            draw.ellipse([(cart_x + 44, cart_y + 32), (cart_x + 52, cart_y + 40)], fill=(255, 255, 255))

            text_line1 = "TAP LINK BELOW TO ORDER"
            text_line2 = "Flash Sale Deal • Limited Stock"
            draw.text((badge_x + 135, badge_y + 30), text_line1, fill=(255, 255, 255), font=font_cta)
            draw.text((badge_x + 210, badge_y + 94), text_line2, fill=(255, 245, 200), font=font_sub)

            arrow_x = badge_x + badge_w - 75
            arrow_y = badge_y + 40
            draw.line([(arrow_x, arrow_y), (arrow_x, arrow_y + 30)], fill=(255, 255, 255), width=5)
            draw.polygon([(arrow_x - 14, arrow_y + 22), (arrow_x + 14, arrow_y + 22), (arrow_x, arrow_y + 42)], fill=(255, 255, 255))

        frame = overlay.convert("RGB")
        proc.stdin.write(frame.tobytes())

    proc.stdin.close()
    proc.wait()

    print(f"Muxing audio and burning subtitles to {OUTPUT_VIDEO}...")
    mux_cmd = [
        "ffmpeg", "-y",
        "-i", str(TEMP_VIDEO),
        "-i", str(AUDIO_FILE),
        "-vf", f"ass={ASS_FILE}",
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "18",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        str(OUTPUT_VIDEO)
    ]
    subprocess.run(mux_cmd, check=True)
    print(f"DONE! Finished video delivered to: {OUTPUT_VIDEO}")

if __name__ == "__main__":
    main()
