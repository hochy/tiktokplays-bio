#!/usr/bin/env python3
"""
Renders a 10-12s First-Person POV TikTok Shop AI UGC Video
Compliant with David Mar's Blueprint:
- Exposure Plus Winner: KAWAII KOI "Sip If" Adult Drinking Game (1.8K sold, 67 reviews)
- 10.6s duration
- Dynamic handheld POV camera motion
- Synchronized high-impact TikTok captions
- Animated TikTok Shop CTA banner
"""

import math
import os
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

WORKSPACE = Path("/home/jeremy/Documents/antigravity/keen-rutherford")
PHONESHARE = Path("/home/jeremy/PhoneShare")
OUTPUT_VIDEO = PHONESHARE / "tiktok_shop_sip_if_ugc_10s.mp4"

IMG_BOX = Path("/home/jeremy/.gemini/antigravity/brain/0897bcba-1d1b-43be-88af-52ee1c15228d/sip_if_real_box_1794800626107.jpg")
IMG_CARD = Path("/home/jeremy/.gemini/antigravity/brain/0897bcba-1d1b-43be-88af-52ee1c15228d/sip_if_real_card_1794800642797.jpg")

AUDIO_FILE = Path("/tmp/sip_voice.mp3")
ASS_FILE = Path("/tmp/sip_ugc.ass")
TEMP_VIDEO = Path("/tmp/sip_visual_raw.mp4")

WIDTH = 1080
HEIGHT = 1920
FPS = 30
DURATION = 10.55
TOTAL_FRAMES = int(DURATION * FPS)
CUT_FRAME = int(3.7 * FPS)  # Switch from box to card at 3.7s

FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

def generate_subtitles():
    """Builds bold, high-retention TikTok subtitle events."""
    ass_content = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {WIDTH}
PlayResY: {HEIGHT}
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: TikTokMain,Liberation Sans,68,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,5,3,8,40,40,240,1
Style: TikTokHighlight,Liberation Sans,72,&H0000FFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,6,3,8,40,40,240,1
Style: TikTokAlert,Liberation Sans,74,&H002BF7FE,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,6,4,8,40,40,240,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:00:01.30,TikTokAlert,,0,0,240,,DO NOT PLAY THIS GAME
Dialogue: 0,0:00:01.30,0:00:02.50,TikTokMain,,0,0,240,,unless you want all your...
Dialogue: 0,0:00:02.50,0:00:03.65,TikTokHighlight,,0,0,240,,SECRETS EXPOSED!
Dialogue: 0,0:00:03.70,0:00:05.10,TikTokMain,,0,0,240,,Look at this card:
Dialogue: 0,0:00:05.10,0:00:06.90,TikTokHighlight,,0,0,240,,"SIP IF YOU STILL HAVE\\nYOUR EX'S LOCATION"
Dialogue: 0,0:00:06.90,0:00:08.00,TikTokMain,,0,0,240,,Everyone was drinking!
Dialogue: 0,0:00:08.00,0:00:09.30,TikTokHighlight,,0,0,240,,LINKED IN TIKTOK SHOP
Dialogue: 0,0:00:09.30,0:00:10.55,TikTokAlert,,0,0,240,,GET IT BEFORE IT SELLS OUT!
"""
    ASS_FILE.write_text(ass_content, encoding="utf-8")
    print(f"Generated subtitles at {ASS_FILE}")

def main():
    generate_subtitles()

    # Load and scale base images to 1080x1920 canvas
    img_box_raw = Image.open(IMG_BOX).convert("RGB")
    img_card_raw = Image.open(IMG_CARD).convert("RGB")

    def prepare_base(img):
        # Scale to cover 1080x1920 with high quality
        iw, ih = img.size
        target_ratio = WIDTH / HEIGHT
        src_ratio = iw / ih

        if src_ratio > target_ratio:
            # Crop width
            new_w = int(ih * target_ratio)
            left = (iw - new_w) // 2
            cropped = img.crop((left, 0, left + new_w, ih))
        else:
            # Crop height
            new_h = int(iw / target_ratio)
            top = (ih - new_h) // 2
            cropped = img.crop((0, top, iw, top + new_h))

        # Oversample by 10% for smooth zoom/pan without pixelation
        return cropped.resize((int(WIDTH * 1.15), int(HEIGHT * 1.15)), Image.Resampling.LANCZOS)

    box_oversized = prepare_base(img_box_raw)
    card_oversized = prepare_base(img_card_raw)
    ow, oh = box_oversized.size

    # Prepare FFmpeg rawvideo pipe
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
        font_cta = ImageFont.truetype(FONT_BOLD, 46)
        font_sub = ImageFont.truetype(FONT_BOLD, 30)
    except Exception:
        font_cta = ImageFont.load_default()
        font_sub = ImageFont.load_default()

    print(f"Rendering {TOTAL_FRAMES} frames...")
    for frame_idx in range(TOTAL_FRAMES):
        t = frame_idx / FPS

        if frame_idx < CUT_FRAME:
            # Scene 1: Handheld Box shot (0.0 to 3.7s)
            progress = frame_idx / CUT_FRAME
            zoom = 1.0 + (progress * 0.06)  # Subtle push-in 1.0 -> 1.06
            # Handheld natural micro-drift
            drift_x = math.sin(t * 2.5) * 12
            drift_y = math.cos(t * 1.8) * 8

            crop_w = int(WIDTH * 1.15 / zoom)
            crop_h = int(HEIGHT * 1.15 / zoom)
            cx = (ow // 2) + int(drift_x)
            cy = (oh // 2) + int(drift_y)

            x1 = max(0, min(ow - crop_w, cx - (crop_w // 2)))
            y1 = max(0, min(oh - crop_h, cy - (crop_h // 2)))

            frame = box_oversized.crop((x1, y1, x1 + crop_w, y1 + crop_h))
            frame = frame.resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR)

        else:
            # Scene 2: Close-up card shot (3.7 to 10.55s)
            scene2_frames = TOTAL_FRAMES - CUT_FRAME
            p2 = (frame_idx - CUT_FRAME) / scene2_frames
            zoom = 1.02 + (p2 * 0.08)  # Gradual zoom on card text

            drift_x = math.sin(t * 2.0) * 10
            drift_y = math.cos(t * 1.5) * 6

            crop_w = int(WIDTH * 1.15 / zoom)
            crop_h = int(HEIGHT * 1.15 / zoom)
            cx = (ow // 2) + int(drift_x)
            # Center slightly lower towards hands holding the card
            cy = int(oh * 0.52) + int(drift_y)

            x1 = max(0, min(ow - crop_w, cx - (crop_w // 2)))
            y1 = max(0, min(oh - crop_h, cy - (crop_h // 2)))

            frame = card_oversized.crop((x1, y1, x1 + crop_w, y1 + crop_h))
            frame = frame.resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR)

        # Draw TikTok Shop callout badge during CTA (from 7.5s onwards)
        if t >= 7.2:
            cta_overlay = frame.convert("RGBA")
            draw = ImageDraw.Draw(cta_overlay)

            # Bounce animation
            bounce = abs(math.sin((t - 7.2) * 5)) * 12
            badge_y = int(1420 - bounce)
            badge_w = 900
            badge_h = 160
            badge_x = (WIDTH - badge_w) // 2

            # Vibrant orange/coral TikTok Shop cart pill
            draw.rounded_rectangle(
                [(badge_x, badge_y), (badge_x + badge_w, badge_y + badge_h)],
                radius=32,
                fill=(255, 107, 0, 240),
                outline=(255, 255, 255, 255),
                width=4
            )

            # Shopping cart vector icon
            cart_x = badge_x + 55
            cart_y = badge_y + 35
            draw.line([(cart_x, cart_y), (cart_x + 10, cart_y), (cart_x + 20, cart_y + 28), (cart_x + 52, cart_y + 28), (cart_x + 60, cart_y + 8), (cart_x + 16, cart_y + 8)], fill=(255, 255, 255), width=4)
            draw.ellipse([(cart_x + 22, cart_y + 32), (cart_x + 30, cart_y + 40)], fill=(255, 255, 255))
            draw.ellipse([(cart_x + 44, cart_y + 32), (cart_x + 52, cart_y + 40)], fill=(255, 255, 255))

            # Centered CTA text
            text_line1 = "TAP LINK BELOW TO ORDER"
            text_line2 = "Flash Sale Deal • Limited Stock"
            draw.text((badge_x + 135, badge_y + 32), text_line1, fill=(255, 255, 255), font=font_cta)
            draw.text((badge_x + 210, badge_y + 98), text_line2, fill=(255, 245, 200), font=font_sub)

            # Downward vector arrow
            arrow_x = badge_x + badge_w - 75
            arrow_y = badge_y + 40
            draw.line([(arrow_x, arrow_y), (arrow_x, arrow_y + 30)], fill=(255, 255, 255), width=5)
            draw.polygon([(arrow_x - 14, arrow_y + 22), (arrow_x + 14, arrow_y + 22), (arrow_x, arrow_y + 42)], fill=(255, 255, 255))

            frame = cta_overlay.convert("RGB")

        # Pipe frame bytes
        proc.stdin.write(frame.tobytes())

    proc.stdin.close()
    proc.wait()
    print("Visual stream rendered successfully.")

    # Mux visual with voiceover and burned-in subtitles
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
