#!/usr/bin/env python3
"""
Automated Background Ingestion Engine for @TiktokPlaysGames
Downloads and pre-transcodes high-CTR viral background gameplay clips:
- Subway Surfers (Endless runner)
- GTA V Mega Ramp (Car parkour / stunt jumps)
- Satisfying Kinetic Sand ASMR (Hypnotic visual loop)
- BeamNG.drive Mega Ramp (Physics car crashes)
Outputs ready-to-render:
- 1080x1920 60fps vertical clips (/home/jeremy/PhoneShare/backgrounds/vertical/)
- 1920x1080 60fps horizontal clips (/home/jeremy/PhoneShare/backgrounds/horizontal/)
"""

import os
import sys
import subprocess
from pathlib import Path

VENV_YTDLP = "/home/jeremy/Documents/antigravity/keen-rutherford/toolkit/venv/bin/yt-dlp"
OUT_VERT = Path("/home/jeremy/PhoneShare/backgrounds/vertical")
OUT_HORIZ = Path("/home/jeremy/PhoneShare/backgrounds/horizontal")
TEMP_DIR = Path("/tmp/bg_raw")

SOURCES = [
    {
        "name": "subway_surfers",
        "url": "https://www.youtube.com/watch?v=i0M4ARe9v0Y",
        "section": "*00:00-02:30"
    },
    {
        "name": "gta_mega_ramp",
        "url": "https://www.youtube.com/watch?v=VS3D8bgYhf4",
        "section": "*00:00-02:30"
    },
    {
        "name": "satisfying_sand",
        "url": "https://www.youtube.com/watch?v=8BYrvVeejzg",
        "section": "*00:00-02:30"
    },
    {
        "name": "beamng_ramp",
        "url": "https://www.youtube.com/watch?v=wLkV32JSY8E",
        "section": "*00:00-02:30"
    }
]

def process_source(src):
    name = src["name"]
    url = src["url"]
    section = src["section"]
    
    OUT_VERT.mkdir(parents=True, exist_ok=True)
    OUT_HORIZ.mkdir(parents=True, exist_ok=True)
    TEMP_DIR.mkdir(parents=True, exist_ok=True)
    
    vert_target = OUT_VERT / f"{name}.mp4"
    horiz_target = OUT_HORIZ / f"{name}.mp4"
    raw_mp4 = TEMP_DIR / f"{name}_raw.mp4"

    if vert_target.exists() and horiz_target.exists():
        print(f"⏩ Background '{name}' already exists in both formats. Skipping.")
        return

    # Check if raw already downloaded in /tmp
    if not raw_mp4.exists():
        print(f"\n📥 Downloading '{name}' ({section}) via yt-dlp...")
        cmd_dl = [
            VENV_YTDLP,
            "-f", "bestvideo[height<=1080][vcodec^=avc1]/bestvideo[height<=1080]/best[height<=1080]",
            "--download-sections", section,
            url,
            "-o", str(raw_mp4)
        ]
        subprocess.run(cmd_dl, check=True)

    if not vert_target.exists():
        print(f"✂️ Formatting '{name}' to 1080x1920 60fps vertical...")
        cmd_vert = [
            "ffmpeg", "-y",
            "-threads", "16",
            "-i", str(raw_mp4),
            "-vf", "crop=ih*9/16:ih,scale=1080:1920,fps=60",
            "-c:v", "libx264",
            "-preset", "veryfast",
            "-threads", "16",
            "-crf", "20",
            "-an",
            str(vert_target)
        ]
        subprocess.run(cmd_vert, check=True)
    else:
        print(f"⏩ Vertical '{name}' already exists. Skipping vertical.")

    if not horiz_target.exists():
        print(f"✂️ Formatting '{name}' to 1920x1080 60fps horizontal...")
        cmd_horiz = [
            "ffmpeg", "-y",
            "-threads", "16",
            "-i", str(raw_mp4),
            "-vf", "scale=1920:1080,fps=60",
            "-c:v", "libx264",
            "-preset", "veryfast",
            "-threads", "16",
            "-crf", "20",
            "-an",
            str(horiz_target)
        ]
        subprocess.run(cmd_horiz, check=True)
    else:
        print(f"⏩ Horizontal '{name}' already exists. Skipping horizontal.")
    
    print(f"✅ Successfully processed '{name}' in vertical & horizontal libraries.")

def main():
    print("🚀 Starting Background Video Ingestion Pipeline...")
    # Also check if existing /tmp/raw_subway.mp4 exists
    raw_subway = Path("/tmp/raw_subway.mp4")
    if raw_subway.exists() and not (TEMP_DIR / "subway_surfers_raw.mp4").exists():
        import shutil
        TEMP_DIR.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(str(raw_subway), str(TEMP_DIR / "subway_surfers_raw.mp4"))

    for src in SOURCES:
        try:
            process_source(src)
        except Exception as e:
            print(f"❌ Failed to process {src['name']}: {e}")

    print("\n🎉 Background library update complete!")
    print("\nVertical Backgrounds:")
    for f in sorted(OUT_VERT.glob("*.mp4")):
        print(f"  - {f.name} ({f.stat().st_size / (1024*1024):.1f} MB)")

    print("\nHorizontal Backgrounds:")
    for f in sorted(OUT_HORIZ.glob("*.mp4")):
        print(f"  - {f.name} ({f.stat().st_size / (1024*1024):.1f} MB)")

if __name__ == "__main__":
    main()
