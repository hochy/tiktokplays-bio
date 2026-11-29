#!/usr/bin/env python3
"""
Render Engine for BookTok Contest Videos 4 & 5
(The Hunger Games: Sunrise on the Reaping)
Generates Edge-TTS narration, VTT-to-ASS chunked subtitles, and renders high-retention 1080x1920 MP4s.
"""

import os
import re
import shutil
import subprocess
from pathlib import Path

WORKSPACE = Path("/home/jeremy/Documents/antigravity/keen-rutherford")
HG_DIR = WORKSPACE / "assets/hunger_games"
UPLOADS_DIR = WORKSPACE / "uploads"
PHONESHARE_DIR = Path("/home/jeremy/PhoneShare")
EDGE_TTS_BIN = WORKSPACE / "toolkit/venv/bin/edge-tts"

UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
PHONESHARE_DIR.mkdir(parents=True, exist_ok=True)

CLIP_SUNRISE = HG_DIR / "clip_sunrise.mp4"
CLIP_BALLAD = HG_DIR / "clip_ballad.mp4"
CLIP_CATCHING = HG_DIR / "clip_catching_fire.mp4"

VIDEOS = {
    "video4_forcefield": {
        "title": "The Forcefield Flaw That Humiliated President Snow",
        "audio": HG_DIR / "vo_video4_forcefield.mp3",
        "vtt": HG_DIR / "vo_video4_forcefield.vtt",
        "ass": HG_DIR / "sub_video4_forcefield.ass",
        "output": UPLOADS_DIR / "hunger_games_04_forcefield_secret.mp4",
        "phone_output": PHONESHARE_DIR / "hunger_games_04_forcefield_secret.mp4",
        "badge": "THE 50TH HUNGER GAMES • THE FORCEFIELD SECRET",
        "hook_title": "THE FATAL CAPITOL FLAW",
        "hook_sub": "How Haymitch Used The Arena Forcefield To Win",
        "voice": "en-US-ChristopherNeural",
        "rate": "+4%",
        "text": (
            "The biggest secret in Hunger Games history wasn't that Haymitch Abernathy won the 50th Games. "
            "It was how he exposed the Capitol's fatal engineering flaw on live television. "
            "In the Second Quarter Quell, the Gamemakers built an arena bordered by an invisible electromagnetic forcefield high in the mountains. "
            "When Haymitch discovered a small pebble bounced off thin air, he realized the arena wasn't infinite. "
            "In his final battle against Silka, the District 1 Career tribute, Haymitch let her throw her deadly battleaxe. "
            "Instead of blocking it, he stepped aside. "
            "The axe struck the forcefield at full velocity, reversed trajectory, and eliminated Silka. "
            "The Capitol cut the broadcast immediately. "
            "Why? Because Haymitch proved to all twelve districts that the Capitol's invincible barriers could be used against them. "
            "Suzanne Collins shows us in Sunrise on the Reaping why this single moment started the countdown to rebellion."
        ),
        "segments": [
            (CLIP_SUNRISE, 35.0, 10.0),   # Arena mountains & cliff
            (CLIP_CATCHING, 60.0, 12.0),  # Forcefield shimmer / tension
            (CLIP_BALLAD, 100.0, 10.0),   # Capitol control room / gamemakers panic
            (CLIP_SUNRISE, 60.0, 11.0),   # Battle action / volcano
            (CLIP_CATCHING, 75.0, 9.0),   # Forcefield impact
            (CLIP_BALLAD, 120.0, 8.0),    # Snow reaction
            (CLIP_SUNRISE, 2.0, 8.0),     # Sunrise title card
        ]
    },
    "video5_victors": {
        "title": "The Secret Victors Alliance Before Katniss Everdeen",
        "audio": HG_DIR / "vo_video5_victors.mp3",
        "vtt": HG_DIR / "vo_video5_victors.vtt",
        "ass": HG_DIR / "sub_video5_victors.ass",
        "output": UPLOADS_DIR / "hunger_games_05_victors_alliance.mp4",
        "phone_output": PHONESHARE_DIR / "hunger_games_05_victors_alliance.mp4",
        "badge": "PANEM HISTORY • THE SECRET ALLIANCE",
        "hook_title": "THE REBELLION BEFORE KATNISS",
        "hook_sub": "The Secret Underground Network Haymitch Spent 24 Years Building",
        "voice": "en-US-ChristopherNeural",
        "rate": "+4%",
        "text": (
            "Everyone thinks the rebellion started when Katniss Everdeen volunteered for Prim. "
            "But the secret Victors Alliance was already operating in the shadows for years before the 74th Games. "
            "After President Snow murdered Haymitch's entire family for humiliating the Capitol, Haymitch realized a lone Victor could never survive. "
            "Working behind closed doors during the annual Victor banquets, Haymitch established secret ties with Beetee from District 3, Johanna Mason from District 7, and Finnick Odair from District 4. "
            "Even Plutarch Heavensbee was quietly communicating with them from inside the Capitol hierarchy. "
            "Katniss didn't create the rebellion; she was the spark that ignited an underground network that Haymitch spent twenty-four years constructing. "
            "In Sunrise on the Reaping, we finally witness the brutal grief and fury that turned Haymitch from a traumatized teenager into the mastermind of Panem's revolution."
        ),
        "segments": [
            (CLIP_CATCHING, 15.0, 10.0),  # Victor tour / banquet
            (CLIP_BALLAD, 110.0, 10.0),   # Capitol intrigue
            (CLIP_CATCHING, 90.0, 12.0),  # Finnick / Johanna / Beetee
            (CLIP_SUNRISE, 80.0, 11.0),   # Young Haymitch determination
            (CLIP_BALLAD, 140.0, 9.0),    # Snow watching closely
            (CLIP_CATCHING, 115.0, 8.0),  # Rebellion spark
            (CLIP_SUNRISE, 1.0, 8.0),     # Sunrise title card
        ]
    }
}

def parse_time(t_str):
    parts = re.split(r'[:,\.]', t_str.strip())
    h = int(parts[0])
    m = int(parts[1])
    s = int(parts[2])
    ms = int(parts[3])
    return h * 3600 + m * 60 + s + ms / 1000.0

def sec_to_ass(s):
    h = int(s // 3600)
    m = int((s % 3600) // 60)
    sec = s % 60
    return f"{h}:{m:02d}:{sec:05.2f}"

def generate_tts_and_ass(vid_key, cfg):
    print(f"\n--- [1/2] Generating TTS & Subtitles for {cfg['title']} ---")
    cmd = [
        str(EDGE_TTS_BIN),
        "--voice", cfg["voice"],
        "--rate", cfg["rate"],
        "--text", cfg["text"],
        "--write-media", str(cfg["audio"]),
        "--write-subtitles", str(cfg["vtt"])
    ]
    subprocess.check_call(cmd)
    print(f"Generated audio: {cfg['audio']}")

    vtt_text = cfg["vtt"].read_text(encoding="utf-8")
    blocks = re.findall(r'(\d{2}:\d{2}:\d{2}[,\.]\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2}[,\.]\d{3})\s*\n(.*?)(?=\n\n|\Z)', vtt_text, re.DOTALL)

    lines = [
        "[Script Info]",
        f"Title: {cfg['title']}",
        "ScriptType: v4.00+",
        "WrapStyle: 0",
        "ScaledBorderAndShadow: yes",
        "YCbCr Matrix: TV.601",
        "PlayResX: 1080",
        "PlayResY: 1920",
        "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        "Style: TikTokViral,Liberation Sans,66,&H0000FFFF,&H00000000,&H00000000,&HA0000000,-1,0,0,0,100,100,0,0,1,8,4,2,40,40,620,1",
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"
    ]

    for start_str, end_str, caption_text in blocks:
        start_sec = parse_time(start_str)
        end_sec = parse_time(end_str)
        caption_clean = re.sub(r'<[^>]+>', '', caption_text).strip()
        words = caption_clean.split()
        if not words:
            continue

        chunk_size = 3
        chunks = [words[i:i + chunk_size] for i in range(0, len(words), chunk_size)]
        chunk_dur = (end_sec - start_sec) / len(chunks)

        for idx, chunk in enumerate(chunks):
            c_start = start_sec + idx * chunk_dur
            c_end = start_sec + (idx + 1) * chunk_dur
            chunk_str = " ".join(chunk).upper()
            lines.append(f"Dialogue: 0,{sec_to_ass(c_start)},{sec_to_ass(c_end)},TikTokViral,,0,0,0,,{chunk_str}")

    cfg["ass"].write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated ASS subtitles: {cfg['ass']}")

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
    print(f"\n--- [2/2] Rendering Video: {cfg['title']} ---")
    total_dur = get_audio_duration(cfg["audio"])
    print(f"Target duration: {total_dur:.2f}s")

    num_segs = len(cfg["segments"])
    seg_time = total_dur / num_segs

    inputs = []
    filter_chains = []
    concat_nodes = []

    for i, (clip_path, start_t, orig_dur) in enumerate(cfg["segments"]):
        inputs.extend(["-ss", str(start_t), "-t", str(seg_time + 0.5), "-i", str(clip_path)])
        chain = (
            f"[{i}:v]split=2[vbg_{i}][vfg_{i}];"
            f"[vbg_{i}]scale=54:96:force_original_aspect_ratio=increase,crop=54:96,scale=1080:1920:flags=bilinear,drawbox=w=1080:h=1920:color=black@0.4:t=fill[bg_blur_{i}];"
            f"[vfg_{i}]scale=1080:1920:force_original_aspect_ratio=decrease[fg_{i}];"
            f"[bg_blur_{i}][fg_{i}]overlay=(W-w)/2:(H-h)/2,trim=duration={seg_time},setpts=PTS-STARTPTS[seg_{i}]"
        )
        filter_chains.append(chain)
        concat_nodes.append(f"[seg_{i}]")

    concat_expr = "".join(concat_nodes) + f"concat=n={num_segs}:v=1:a=0[vraw];"

    badge_text = cfg["badge"].replace(":", "\\:").replace("'", "\\'")
    hook_title = cfg["hook_title"].replace(":", "\\:").replace("'", "\\'")
    hook_sub = cfg["hook_sub"].replace(":", "\\:").replace("'", "\\'")

    overlay_filters = (
        f"[vraw]"
        f"drawbox=y=0:w=1080:h=320:color=black@0.45:t=fill,"
        f"drawbox=x=80:y=120:w=920:h=64:color=0xB8860B@0.9:t=fill,"
        f"drawbox=x=80:y=120:w=920:h=64:color=white@0.8:t=3,"
        f"drawtext=fontfile=/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf:text='{badge_text}':fontcolor=white:fontsize=30:x=(w-text_w)/2:y=138,"
        f"drawbox=enable='between(t,0,4.5)':x=60:y=460:w=960:h=210:color=black@0.85:t=fill,"
        f"drawbox=enable='between(t,0,4.5)':x=60:y=460:w=960:h=210:color=gold@0.9:t=4,"
        f"drawtext=enable='between(t,0,4.5)':fontfile=/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf:text='{hook_title}':fontcolor=gold:fontsize=40:x=(w-text_w)/2:y=500,"
        f"drawtext=enable='between(t,0,4.5)':fontfile=/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf:text='{hook_sub}':fontcolor=white:fontsize=24:x=(w-text_w)/2:y=575,"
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
    print(f"✅ Render complete: {cfg['output']}")

    shutil.copy2(cfg["output"], cfg["phone_output"])
    print(f"📲 Delivered to PhoneShare: {cfg['phone_output']}")

def main():
    for vid_key, cfg in VIDEOS.items():
        generate_tts_and_ass(vid_key, cfg)
        render_video(vid_key, cfg)
    print("\n🎉 VIDEOS 4 & 5 SUCCESSFULLY GENERATED & DELIVERED!")

if __name__ == "__main__":
    main()
