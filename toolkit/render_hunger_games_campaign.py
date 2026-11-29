#!/usr/bin/env python3
"""
Master Render Engine for The Hunger Games: Sunrise on the Reaping Campaign Videos
Produces 3 high-octane 1080x1920 MP4 videos formatted for TikTok contest eligibility.
"""

import sys
import shutil
import subprocess
from pathlib import Path

WORKSPACE = Path("/home/jeremy/Documents/antigravity/keen-rutherford")
HG_DIR = WORKSPACE / "assets/hunger_games"
UPLOADS_DIR = WORKSPACE / "uploads"
PHONESHARE_DIR = Path("/home/jeremy/PhoneShare")

UPLOADS_DIR.mkdir(parents=True, exist_ok=True)

# Clips
CLIP_SUNRISE = HG_DIR / "clip_sunrise.mp4"
CLIP_BALLAD = HG_DIR / "clip_ballad.mp4"
CLIP_CATCHING = HG_DIR / "clip_catching_fire.mp4"
KEY_ART = HG_DIR / "official_key_art_haymitch_snow.jpg"

CONFIGS = {
    "video1_lore": {
        "title": "Why President Snow Feared Haymitch Abernathy",
        "audio": HG_DIR / "vo_video1_lore.mp3",
        "ass": HG_DIR / "sub_video1_lore.ass",
        "output": UPLOADS_DIR / "hunger_games_01_haymitch_lore.mp4",
        "phone_output": PHONESHARE_DIR / "hunger_games_01_haymitch_lore.mp4",
        "badge": "THE 50TH HUNGER GAMES • LORE",
        "hook_title": "WHY SNOW FEARED HAYMITCH",
        "hook_sub": "The Victor Who Broke The Capitol 24 Years Before Katniss",
        # Video montage segments (source, start_sec, duration)
        "segments": [
            (CLIP_CATCHING, 10.0, 7.5),   # Haymitch in Catching Fire / tribute announcement
            (CLIP_BALLAD, 15.0, 10.0),    # Capitol / Coriolanus Snow intimidation
            (CLIP_SUNRISE, 5.0, 12.0),    # Sunrise arena visuals
            (CLIP_BALLAD, 45.0, 14.0),    # Snow watching / games broadcast
            (CLIP_SUNRISE, 20.0, 12.0),   # Volcano / arena tension
            (CLIP_CATCHING, 35.0, 10.0),  # Haymitch close-up / Mockingjay tension
            (CLIP_SUNRISE, 1.0, 8.0),     # Sunrise on the Reaping title card
        ]
    },
    "video2_arena": {
        "title": "The Deadliest Arena in Panem History: The 50th Quarter Quell",
        "audio": HG_DIR / "vo_video2_arena.mp3",
        "ass": HG_DIR / "sub_video2_arena.ass",
        "output": UPLOADS_DIR / "hunger_games_02_deadliest_arena.mp4",
        "phone_output": PHONESHARE_DIR / "hunger_games_02_deadliest_arena.mp4",
        "badge": "50TH QUARTER QUELL • ARENA BREAKDOWN",
        "hook_title": "THE DEADLIEST ARENA IN PANEM",
        "hook_sub": "Why The Second Quarter Quell Was Pure Psychological Horror",
        "segments": [
            (CLIP_SUNRISE, 8.0, 9.0),     # Beautiful valley illusion
            (CLIP_BALLAD, 30.0, 11.0),    # Tributes in the arena / nature traps
            (CLIP_SUNRISE, 18.0, 12.0),   # Poison rivers & mountains
            (CLIP_BALLAD, 55.0, 12.0),    # Chaos in arena / beasts
            (CLIP_SUNRISE, 28.0, 12.0),   # Active volcano erupting
            (CLIP_CATCHING, 48.0, 8.0),   # Arena destruction / forcefield
            (CLIP_SUNRISE, 2.0, 8.0),     # Sunrise logo / title card
        ]
    },
    "video3_parallels": {
        "title": "Young Snow vs Young Haymitch: The Genesis of Rebellion",
        "audio": HG_DIR / "vo_video3_parallels.mp3",
        "ass": HG_DIR / "sub_video3_parallels.ass",
        "output": UPLOADS_DIR / "hunger_games_03_snow_vs_haymitch.mp4",
        "phone_output": PHONESHARE_DIR / "hunger_games_03_snow_vs_haymitch.mp4",
        "badge": "CORIOLANUS SNOW VS HAYMITCH",
        "hook_title": "TWO SIDES OF THE SAME COIN",
        "hook_sub": "The Tyrant Who Built The System vs The Victor Who Exposed It",
        "segments": [
            (CLIP_BALLAD, 5.0, 9.0),      # Young Snow academy
            (CLIP_CATCHING, 5.0, 9.0),    # Young Haymitch recap
            (CLIP_BALLAD, 70.0, 12.0),    # Snow in the arena / ruthless
            (CLIP_SUNRISE, 12.0, 12.0),   # Haymitch in the 50th Quell
            (CLIP_BALLAD, 85.0, 10.0),    # Snow triumph / "Snow lands on top"
            (CLIP_SUNRISE, 25.0, 8.0),    # Sunrise climactic action
            (CLIP_SUNRISE, 1.0, 8.0),     # Title card / final clash
        ]
    }
}

def get_audio_duration(audio_file):
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(audio_file)
    ]
    res = subprocess.check_output(cmd).decode().strip()
    return float(res)

def render_video(vid_key, cfg):
    print(f"\n==========================================")
    print(f"🎬 RENDERING: {cfg['title']}")
    print(f"==========================================")

    total_dur = get_audio_duration(cfg["audio"])
    print(f"Target duration: {total_dur:.2f}s")

    # Build segment inputs and filter complex
    # Each segment is converted to 1080x1920 vertical format:
    # 1. Scaled with blur background or zoomed-and-cropped center
    # 2. Faded between segments
    
    inputs = []
    filter_chains = []
    concat_nodes = []

    # Calculate proportional time for each segment
    num_segs = len(cfg["segments"])
    seg_time = total_dur / num_segs

    for i, (clip_path, start_t, orig_dur) in enumerate(cfg["segments"]):
        inputs.extend(["-ss", str(start_t), "-t", str(seg_time + 0.5), "-i", str(clip_path)])
        
        # Scale & center crop to 1080x1920 with high performance bilinear blur background
        chain = (
            f"[{i}:v]split=2[vbg_{i}][vfg_{i}];"
            f"[vbg_{i}]scale=54:96:force_original_aspect_ratio=increase,crop=54:96,scale=1080:1920:flags=bilinear,drawbox=w=1080:h=1920:color=black@0.4:t=fill[bg_blur_{i}];"
            f"[vfg_{i}]scale=1080:1920:force_original_aspect_ratio=decrease[fg_{i}];"
            f"[bg_blur_{i}][fg_{i}]overlay=(W-w)/2:(H-h)/2,trim=duration={seg_time},setpts=PTS-STARTPTS[seg_{i}]"
        )
        filter_chains.append(chain)
        concat_nodes.append(f"[seg_{i}]")

    concat_expr = "".join(concat_nodes) + f"concat=n={num_segs}:v=1:a=0[vraw];"

    # Overlay badge pill & hook card during first 4 seconds
    badge_text = cfg["badge"].replace(":", "\\:").replace("'", "\\'")
    hook_title = cfg["hook_title"].replace(":", "\\:").replace("'", "\\'")
    hook_sub = cfg["hook_sub"].replace(":", "\\:").replace("'", "\\'")

    # Draw stylized overlays:
    # Top badge: centered at Y=130
    # Hook card (0 to 4.5s): centered at Y=480
    overlay_filters = (
        f"[vraw]"
        # Top gradient shadow for badge readability
        f"drawbox=y=0:w=1080:h=320:color=black@0.45:t=fill,"
        # Top Badge Pill
        f"drawbox=x=80:y=120:w=920:h=64:color=0xB8860B@0.9:t=fill,"
        f"drawbox=x=80:y=120:w=920:h=64:color=white@0.8:t=3,"
        f"drawtext=fontfile=/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf:text='{badge_text}':fontcolor=white:fontsize=32:x=(w-text_w)/2:y=138,"
        # Hook Card (0.00s to 4.50s)
        f"drawbox=enable='between(t,0,4.5)':x=60:y=460:w=960:h=210:color=black@0.85:t=fill,"
        f"drawbox=enable='between(t,0,4.5)':x=60:y=460:w=960:h=210:color=gold@0.9:t=4,"
        f"drawtext=enable='between(t,0,4.5)':fontfile=/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf:text='{hook_title}':fontcolor=gold:fontsize=42:x=(w-text_w)/2:y=500,"
        f"drawtext=enable='between(t,0,4.5)':fontfile=/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf:text='{hook_sub}':fontcolor=white:fontsize=26:x=(w-text_w)/2:y=575,"
        # Burn in ASS Subtitles
        f"ass={cfg['ass']}:fontsdir=/usr/share/fonts/truetype/liberation[vfinal]"
    )

    full_filter = ";".join(filter_chains) + ";" + concat_expr + overlay_filters

    cmd = [
        "ffmpeg", "-y",
        *inputs,
        "-i", str(cfg["audio"]),
        "-filter_complex", full_filter,
        "-map", "[vfinal]",
        "-map", f"{num_segs}:a",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        "-r", "30",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        str(cfg["output"])
    ]

    print("Launching FFmpeg render...")
    subprocess.check_call(cmd)
    print(f"Render completed: {cfg['output']}")

    # Copy to PhoneShare
    try:
        shutil.copy2(cfg["output"], cfg["phone_output"])
        print(f"📲 Successfully delivered to PhoneShare: {cfg['phone_output']}")
    except Exception as e:
        print(f"Warning: could not copy to PhoneShare: {e}")

def main():
    for vid_key, cfg in CONFIGS.items():
        render_video(vid_key, cfg)
    print("\n🎉 ALL 3 HUNGER GAMES CAMPAIGN VIDEOS SUCCESSFULLY RENDERED & DELIVERED!")

if __name__ == "__main__":
    main()
