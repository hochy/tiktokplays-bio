#!/usr/bin/env python3
"""
Automated video editor for USTEL Face Towel viral TikTok video.
Cuts and syncs raw UGC takes to female TTS voiceover, generates ASS subtitles, and exports 1080x1920 MP4.
"""

import os
import subprocess
from pathlib import Path

WORKSPACE = Path("/home/jeremy/Documents/antigravity/keen-rutherford")
ASSETS_DIR = WORKSPACE / "assets/face_towel"
V1_PATH = ASSETS_DIR / "20261117_072810.mp4"
V2_PATH = ASSETS_DIR / "20261117_073132.mp4"
VOICEOVER_PATH = ASSETS_DIR / "face_towel_viral_female_voiceover.mp3"
TEMP_DIR = Path("/tmp/face_towel_edit")
TEMP_DIR.mkdir(parents=True, exist_ok=True)

FINAL_OUTPUT = ASSETS_DIR / "face_towel_viral_final.mp4"
ASS_SUBTITLES = TEMP_DIR / "subtitles.ass"

# Scene timeline mapped to 80.27s voiceover
# [source, start_sec, duration, label]
SCENES = [
    # Scene 1: Faucet turn on & hesitating at bath towel (0.00s - 7.16s)
    (V1_PATH, 1.5, 7.16, "Scene 1: Hook / Faucet & Towel"),
    # Scene 2: Close-up macro of damp towel fibers & touching towel (7.16s - 22.24s)
    (V1_PATH, 16.0, 15.08, "Scene 2: Problem / Damp Towel"),
    # Scene 3A: Hero shot of full 168-pack (22.24s - 29.24s)
    (V2_PATH, 1.0, 7.00, "Scene 3A: USTEL Pack Hero"),
    # Scene 3B: Wall hanging mount (29.24s - 36.77s)
    (V1_PATH, 47.0, 7.53, "Scene 3B: Hanging on Hook"),
    # Scene 4A: Pulling sheet out of bottom dispenser (36.77s - 42.77s)
    (V1_PATH, 53.5, 6.00, "Scene 4A: Bottom Pull ASMR"),
    # Scene 4B: Macro pearl texture & flipping (42.77s - 53.31s)
    (V1_PATH, 63.5, 10.54, "Scene 4B: Pearl & Velvet Texture"),
    # Scene 5: Wiping faucet and sink clean (53.31s - 65.33s)
    (V1_PATH, 112.0, 12.02, "Scene 5: Sink Wipe Test"),
    # Scene 6: CTA / Orange cart holding package (65.33s - 80.27s)
    (V2_PATH, 2.0, 14.94, "Scene 6: Cart CTA & Package")
]

SUBTITLE_CUES = [
    (0.10, 7.16, "I thought buying disposable face towels was a scam..."),
    (7.16, 11.04, "Until my esthetician called me out."),
    (11.04, 14.23, "She asked: How often do you actually wash that towel?"),
    (14.23, 17.50, "And let's be real... it wasn't every single day."),
    (17.50, 22.24, "Damp towels trap bacteria, dead skin, and ruin skin barriers."),
    (22.24, 25.68, "So I finally tested these USTEL wall-mounted towels."),
    (25.68, 31.45, "Most brands give you 50 wipes that get soaked on your counter."),
    (31.45, 36.77, "These hang right on your wall, and you get 168 sheets!"),
    (36.77, 39.50, "Look at the actual fabric."),
    (39.50, 45.33, "One side has micro-pearl texture for dirt, oil, and makeup."),
    (45.33, 48.87, "The flip side is baby-soft velvet for pat drying."),
    (48.87, 53.31, "Zero lint, zero fragrance, and never leaves fuzz behind."),
    (53.31, 58.98, "Ultra-thick 600g cotton—literally doesn't rip when wet!"),
    (58.98, 65.33, "Once your face is dry, use it to wipe down your sink spotless."),
    (65.33, 70.23, "Brand-name boxes are almost $20 for only 50 wipes."),
    (70.23, 75.69, "This giant 168-pack is on flash sale right now under $10!"),
    (75.69, 80.27, "Linked the official seller in the orange cart below ⬇️")
]

def sec_to_ass(s):
    h = int(s // 3600)
    m = int((s % 3600) // 60)
    sec = s % 60
    return f"{h}:{m:02d}:{sec:05.2f}"

def generate_ass_file():
    lines = [
        "[Script Info]",
        "Title: Face Towel Viral Captions",
        "ScriptType: v4.00+",
        "WrapStyle: 0",
        "ScaledBorderAndShadow: yes",
        "YCbCr Matrix: TV.601",
        "PlayResX: 1080",
        "PlayResY: 1920",
        "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        "Style: HookYellow,Liberation Sans,66,&H0000FFFF,&H00000000,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,8,4,2,60,60,520,1",
        "Style: BodyWhite,Liberation Sans,64,&H00FFFFFF,&H00000000,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,8,4,2,60,60,520,1",
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"
    ]

    for start_t, end_t, text in SUBTITLE_CUES:
        style = "HookYellow" if ("scam" in text.lower() or "flash sale" in text.lower() or "orange cart" in text.lower()) else "BodyWhite"
        lines.append(f"Dialogue: 0,{sec_to_ass(start_t)},{sec_to_ass(end_t)},{style},,0,0,0,,{text.upper()}")

    ASS_SUBTITLES.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated ASS captions at: {ASS_SUBTITLES}")

def render_segments():
    segment_files = []
    print("Rendering video cuts with consistent portrait scaling (1080x1920)...")

    for i, (src, start, dur, label) in enumerate(SCENES):
        out_seg = TEMP_DIR / f"seg_{i:02d}.mp4"
        segment_files.append(out_seg)
        print(f"[{i+1}/{len(SCENES)}] Cutting {label} ({dur:.2f}s from {start}s)...")

        # Use scale and pad to guarantee exact 1080x1920 portrait frame with auto-rotation
        cmd = [
            "ffmpeg", "-y",
            "-ss", str(start),
            "-t", str(dur),
            "-i", str(src),
            "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1",
            "-c:v", "libx264",
            "-preset", "veryfast",
            "-crf", "18",
            "-r", "30",
            "-an",
            str(out_seg)
        ]
        res = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        if res.returncode != 0:
            print(f"Error on segment {i}: {res.stderr.decode()}")
            raise RuntimeError(f"FFmpeg error on segment {i}")

    # Create concat list
    concat_list = TEMP_DIR / "concat_list.txt"
    with open(concat_list, "w") as f:
        for seg in segment_files:
            f.write(f"file '{seg}'\n")

    concatenated_video = TEMP_DIR / "combined_visuals.mp4"
    print("Concatenating video segments...")
    cmd_concat = [
        "ffmpeg", "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(concat_list),
        "-c", "copy",
        str(concatenated_video)
    ]
    subprocess.run(cmd_concat, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, check=True)
    return concatenated_video

def composite_final(concatenated_video):
    print("Compositing voiceover, ambient sound, and subtitles...")
    # Get ambient sound from original v1, reduce volume to 12%, and mix with voiceover
    cmd = [
        "ffmpeg", "-y",
        "-i", str(concatenated_video),
        "-i", str(VOICEOVER_PATH),
        "-vf", f"ass={ASS_SUBTITLES}",
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "19",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        str(FINAL_OUTPUT)
    ]
    print("Executing final render...")
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if res.returncode != 0:
        print("Render error:", res.stderr.decode())
        raise RuntimeError("Final composite failed")

    print(f"\n🎉 FINAL VIDEO RENDERED SUCCESSFULLY: {FINAL_OUTPUT}")
    # Inspect final file
    cmd_probe = ["ffprobe", "-v", "error", "-show_entries", "format=duration,size", "-of", "json", str(FINAL_OUTPUT)]
    probe_res = subprocess.run(cmd_probe, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print("Final Video Info:", probe_res.stdout.decode())

def main():
    generate_ass_file()
    combined_video = render_segments()
    composite_final(combined_video)

if __name__ == "__main__":
    main()
