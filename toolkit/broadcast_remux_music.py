#!/usr/bin/env python3
"""
Broadcast-Grade Remux Engine for Hunger Games Campaign Videos
- Starts Horn of Plenty right at the iconic brass trumpet fanfare (ss=68.0s)
- Normalizes Voiceover to -14 LUFS (punchy broadcast speech)
- Normalizes Horn of Plenty to -20 LUFS (rich, audible cinematic soundtrack)
- Muxes stereo 48kHz audio directly into existing MP4s with 0 video loss
- Updates PhoneShare folder immediately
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
        "name": "hunger_games_01_haymitch_lore.mp4",
        "vo": WORKSPACE / "assets/hunger_games/vo_video1_lore.mp3",
        "video": UPLOADS_DIR / "hunger_games_01_haymitch_lore.mp4",
        "duration": 80.0,
        "fade_out": 78.0
    },
    {
        "name": "hunger_games_02_deadliest_arena.mp4",
        "vo": WORKSPACE / "assets/hunger_games/vo_video2_arena.mp3",
        "video": UPLOADS_DIR / "hunger_games_02_deadliest_arena.mp4",
        "duration": 72.0,
        "fade_out": 70.0
    },
    {
        "name": "hunger_games_03_snow_vs_haymitch.mp4",
        "vo": WORKSPACE / "assets/hunger_games/vo_video3_parallels.mp3",
        "video": UPLOADS_DIR / "hunger_games_03_snow_vs_haymitch.mp4",
        "duration": 61.0,
        "fade_out": 59.0
    }
]

def process_video(item):
    print(f"\nProcessing {item['name']} with loud cinematic Horn of Plenty...")
    temp_out = UPLOADS_DIR / f"loud_{item['name']}"
    
    # Starting BGM at 68.0s hits the iconic brass fanfare immediately
    filter_expr = (
        "[0:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-14:TP=-1.0:LRA=9[vo];"
        f"[1:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-19:TP=-1.5:LRA=11,afade=t=in:st=0:d=1.5,afade=t=out:st={item['fade_out']}:d=2[bgm];"
        "[vo][bgm]amix=inputs=2:duration=first:dropout_transition=0:weights=1.0 0.85[aout]"
    )

    cmd = [
        "ffmpeg", "-y",
        "-i", str(item["vo"]),
        "-ss", "68.0", "-i", str(BGM),
        "-i", str(item["video"]),
        "-filter_complex", filter_expr,
        "-map", "2:v",
        "-map", "[aout]",
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "256k",
        str(temp_out)
    ]
    subprocess.check_call(cmd)
    
    # Overwrite uploads file
    temp_out.replace(item["video"])
    print(f"Updated: {item['video']}")

    # Copy to PhoneShare
    phone_dest = PHONESHARE_DIR / item["name"]
    shutil.copy2(item["video"], phone_dest)
    # Grant full permissions
    phone_dest.chmod(0o777)
    print(f"📲 Delivered to PhoneShare (chmod 777): {phone_dest}")

def main():
    for item in VIDEOS:
        process_video(item)
    print("\n🎉 All 3 videos successfully updated with clear, loud Horn of Plenty music!")

if __name__ == "__main__":
    main()
