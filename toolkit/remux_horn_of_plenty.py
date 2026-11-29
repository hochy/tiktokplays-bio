#!/usr/bin/env python3
"""
Remux all 3 Hunger Games campaign videos with the full-length Horn of Plenty orchestral anthem.
Zero video re-encoding, instant 25x speed remux, delivers updated videos to PhoneShare.
"""

import shutil
import subprocess
from pathlib import Path

WORKSPACE = Path("/home/jeremy/Documents/antigravity/keen-rutherford")
UPLOADS_DIR = WORKSPACE / "uploads"
PHONESHARE_DIR = Path("/home/jeremy/PhoneShare")
BGM = WORKSPACE / "assets/hunger_games/horn_of_plenty_extended.mp3"

VIDEOS = [
    {
        "src": UPLOADS_DIR / "hunger_games_01_haymitch_lore.mp4",
        "phone": PHONESHARE_DIR / "hunger_games_01_haymitch_lore.mp4",
        "duration": 80.0,
        "fade_out_start": 78.0,
        "bgm_vol": 0.22
    },
    {
        "src": UPLOADS_DIR / "hunger_games_02_deadliest_arena.mp4",
        "phone": PHONESHARE_DIR / "hunger_games_02_deadliest_arena.mp4",
        "duration": 72.0,
        "fade_out_start": 70.0,
        "bgm_vol": 0.22
    },
    {
        "src": UPLOADS_DIR / "hunger_games_03_snow_vs_haymitch.mp4",
        "phone": PHONESHARE_DIR / "hunger_games_03_snow_vs_haymitch.mp4",
        "duration": 61.0,
        "fade_out_start": 59.0,
        "bgm_vol": 0.22
    }
]

def remux_video(item):
    src = item["src"]
    tmp_out = src.parent / f"temp_{src.name}"
    
    print(f"Mixing Horn of Plenty soundtrack into: {src.name}...")
    filter_expr = (
        f"[0:a]volume=1.0[vo];"
        f"[1:a]volume={item['bgm_vol']},afade=t=in:st=0:d=1.5,afade=t=out:st={item['fade_out_start']}:d=2[bgm];"
        f"[vo][bgm]amix=inputs=2:duration=first:dropout_transition=2[aout]"
    )

    cmd = [
        "ffmpeg", "-y",
        "-i", str(src),
        "-i", str(BGM),
        "-filter_complex", filter_expr,
        "-map", "0:v",
        "-map", "[aout]",
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        str(tmp_out)
    ]
    subprocess.check_call(cmd)
    
    # Replace master source file
    tmp_out.replace(src)
    print(f"Updated local master: {src}")

    # Copy to PhoneShare
    shutil.copy2(src, item["phone"])
    print(f"📲 Delivered updated video to PhoneShare: {item['phone']}\n")

def main():
    for item in VIDEOS:
        remux_video(item)
    print("🎉 All 3 videos now have the full-length Horn of Plenty orchestral score baked in!")

if __name__ == "__main__":
    main()
