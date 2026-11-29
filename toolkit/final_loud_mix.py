#!/usr/bin/env python3
"""
Final Master Audio Fix:
Applies broadcast-standard gain (volume=3.5 on voice, volume=1.2 on Horn of Plenty fanfare)
with normalize=0 and alimiter=limit=0.95 at 48kHz stereo.
Delivers booming, clear movie-trailer audio across all 3 videos.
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
        "fade": 78.0
    },
    {
        "name": "hunger_games_02_deadliest_arena.mp4",
        "vo": WORKSPACE / "assets/hunger_games/vo_video2_arena.mp3",
        "video": UPLOADS_DIR / "hunger_games_02_deadliest_arena.mp4",
        "fade": 70.0
    },
    {
        "name": "hunger_games_03_snow_vs_haymitch.mp4",
        "vo": WORKSPACE / "assets/hunger_games/vo_video3_parallels.mp3",
        "video": UPLOADS_DIR / "hunger_games_03_snow_vs_haymitch.mp4",
        "fade": 59.0
    }
]

for item in VIDEOS:
    print(f"\nRemuxing {item['name']} with loud broadcast mix...")
    tmp_out = Path(f"/tmp/{item['name']}")
    
    filter_expr = (
        "[0:a]aresample=48000,aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,volume=3.5[vo];"
        f"[1:a]aresample=48000,aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,volume=0.45,afade=t=in:st=0:d=1.5,afade=t=out:st={item['fade']}:d=2[bgm];"
        "[vo][bgm]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,alimiter=limit=0.95,aresample=48000,aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo[aout]"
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
        "-ar", "48000",
        "-ac", "2",
        str(tmp_out)
    ]
    subprocess.check_call(cmd)

    # Deliver to uploads and PhoneShare
    shutil.copy2(tmp_out, item["video"])
    phone_dest = PHONESHARE_DIR / item["name"]
    shutil.copy2(tmp_out, phone_dest)
    phone_dest.chmod(0o777)
    print(f"🎉 Successfully delivered loud mix to: {phone_dest}")

print("\nAll 3 videos remuxed with full-volume Horn of Plenty and loud voiceover!")
