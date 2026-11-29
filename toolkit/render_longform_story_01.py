#!/usr/bin/env python3
"""
Master Video Render Engine for Long-Form Story 01:
"The IT Admin Who Logged Everything"

Renders:
1. Trailer Video: 1080x1920 Vertical (9:16), ~69s, high-impact centered ASS captions + End-Card CTA.
2. Full Master Video: 1920x1080 Horizontal (16:9), ~823s (13.7m), cinematic bottom-third ASS captions + Chapter title cards.
"""

import os
import re
import sys
import json
import subprocess
from pathlib import Path

OUT_DIR = Path("/home/jeremy/PhoneShare/longform")
BG_VERT = Path("/home/jeremy/PhoneShare/backgrounds/vertical/satisfying_sand.mp4")
BG_HORIZ = Path("/home/jeremy/PhoneShare/backgrounds/horizontal/satisfying_sand.mp4")

TRAILER_MP3 = OUT_DIR / "trailer_01_the_it_admin_who_logged_everything.mp3"
TRAILER_VTT = OUT_DIR / "trailer_01_the_it_admin_who_logged_everything.vtt"
TRAILER_ASS = OUT_DIR / "trailer_01_the_it_admin_who_logged_everything.ass"
TRAILER_MP4 = OUT_DIR / "trailer_01_the_it_admin_who_logged_everything.mp4"

FULL_MP3 = OUT_DIR / "story_01_the_it_admin_who_logged_everything.mp3"
FULL_VTT = OUT_DIR / "story_01_the_it_admin_who_logged_everything.vtt"
FULL_ASS = OUT_DIR / "story_01_the_it_admin_who_logged_everything.ass"
FULL_MP4 = OUT_DIR / "story_01_the_it_admin_who_logged_everything.mp4"

METADATA_JSON = OUT_DIR / "story_01_metadata.json"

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

def build_trailer_ass(vtt_file, ass_file):
    text = vtt_file.read_text(encoding="utf-8")
    blocks = re.findall(r'(\d{2}:\d{2}:\d{2}[,\.]\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2}[,\.]\d{3})\s*\n(.*?)(?=\n\n|\Z)', text, re.DOTALL)

    lines = [
        "[Script Info]",
        "Title: TikTok Plays Longform Trailer Captions",
        "ScriptType: v4.00+",
        "WrapStyle: 0",
        "ScaledBorderAndShadow: yes",
        "YCbCr Matrix: TV.601",
        "PlayResX: 1080",
        "PlayResY: 1920",
        "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        "Style: TrailerDefault,Liberation Sans,72,&H00FFFFFF,&H00000000,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,7,3,2,60,60,780,1",
        "Style: TrailerCTA,Liberation Sans,64,&H0000FFFF,&H00000000,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,8,4,2,60,60,350,1",
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"
    ]

    for start_str, end_str, caption_text in blocks:
        start_sec = parse_time(start_str)
        end_sec = parse_time(end_str)
        words = caption_text.strip().split()
        if not words:
            continue
        
        # 3-word chunks for punchy vertical retention
        chunk_size = 3
        chunks = [words[i:i + chunk_size] for i in range(0, len(words), chunk_size)]
        chunk_dur = (end_sec - start_sec) / len(chunks)

        for idx, chunk in enumerate(chunks):
            c_start = start_sec + idx * chunk_dur
            c_end = c_start + chunk_dur
            chunk_text = " ".join(chunk).upper()
            lines.append(f"Dialogue: 0,{sec_to_ass(c_start)},{sec_to_ass(c_end)},TrailerDefault,,0,0,0,,{chunk_text}")

    # Add persistent Call-To-Action banner for the last 15 seconds
    lines.append(f"Dialogue: 1,0:00:54.00,0:01:09.00,TrailerCTA,,0,0,0,,{{\\an8\\bord4\\fscx105\\fscy105}}👉 FULL 13-MIN STORY ON PROFILE 👈")

    ass_file.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated Trailer ASS subtitles: {ass_file}")

def build_full_story_ass(vtt_file, ass_file, metadata_file):
    text = vtt_file.read_text(encoding="utf-8")
    blocks = re.findall(r'(\d{2}:\d{2}:\d{2}[,\.]\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2}[,\.]\d{3})\s*\n(.*?)(?=\n\n|\Z)', text, re.DOTALL)

    lines = [
        "[Script Info]",
        "Title: TikTok Plays Longform Master Captions",
        "ScriptType: v4.00+",
        "WrapStyle: 0",
        "ScaledBorderAndShadow: yes",
        "YCbCr Matrix: TV.601",
        "PlayResX: 1920",
        "PlayResY: 1080",
        "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        "Style: FullDefault,Liberation Sans,52,&H00FFFFFF,&H00000000,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,5,2,2,100,100,85,1",
        "Style: ChapterTitle,Liberation Sans,58,&H0000E5FF,&H00000000,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,6,3,8,100,100,70,1",
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"
    ]

    for start_str, end_str, caption_text in blocks:
        start_sec = parse_time(start_str)
        end_sec = parse_time(end_str)
        words = caption_text.strip().split()
        if not words:
            continue
        
        # 5-word chunks for clean horizontal reading
        chunk_size = 5
        chunks = [words[i:i + chunk_size] for i in range(0, len(words), chunk_size)]
        chunk_dur = (end_sec - start_sec) / len(chunks)

        for idx, chunk in enumerate(chunks):
            c_start = start_sec + idx * chunk_dur
            c_end = c_start + chunk_dur
            chunk_text = " ".join(chunk)
            lines.append(f"Dialogue: 0,{sec_to_ass(c_start)},{sec_to_ass(c_end)},FullDefault,,0,0,0,,{chunk_text}")

    # Add Chapter Cards based on beat word positions
    if metadata_file.exists():
        with open(metadata_file, "r", encoding="utf-8") as f:
            meta = json.load(f)
        
        total_words = sum([len(b["text"].split()) for b in meta["beats"]])
        total_dur = parse_time(blocks[-1][1])
        
        cur_word = 0
        for b in meta["beats"]:
            beat_start_sec = (cur_word / total_words) * total_dur
            beat_end_sec = min(beat_start_sec + 7.0, total_dur)
            b_title = f"CHAPTER {b['beat_num']}: {b['title'].upper()}"
            lines.append(f"Dialogue: 1,{sec_to_ass(beat_start_sec)},{sec_to_ass(beat_end_sec)},ChapterTitle,,0,0,0,,{{\\fade(500,500)}}{b_title}")
            cur_word += len(b["text"].split())

    ass_file.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated Full Story ASS subtitles: {ass_file}")

def render_trailer():
    print("\n=======================================================")
    print("🎬 Rendering 60s Trailer Video (1080x1920 Vertical 9:16)...")
    print("=======================================================")
    build_trailer_ass(TRAILER_VTT, TRAILER_ASS)

    cmd = [
        "ffmpeg", "-y",
        "-stream_loop", "-1",
        "-i", str(BG_VERT),
        "-i", str(TRAILER_MP3),
        "-filter_complex", f"[0:v]ass={str(TRAILER_ASS)}[v]",
        "-map", "[v]",
        "-map", "1:a",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "22",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        str(TRAILER_MP4)
    ]
    subprocess.run(cmd, check=True)
    probe = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(TRAILER_MP4)],
        text=True
    ).strip()
    print(f"🎉 Trailer Video complete: {float(probe):.1f}s -> {TRAILER_MP4}")

def render_full_story():
    print("\n=======================================================")
    print("🎬 Rendering Full Story Master (1920x1080 Horizontal 16:9)...")
    print("=======================================================")
    build_full_story_ass(FULL_VTT, FULL_ASS, METADATA_JSON)

    cmd = [
        "ffmpeg", "-y",
        "-stream_loop", "-1",
        "-i", str(BG_HORIZ),
        "-i", str(FULL_MP3),
        "-filter_complex", f"[0:v]ass={str(FULL_ASS)}[v]",
        "-map", "[v]",
        "-map", "1:a",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-threads", "24",
        "-crf", "22",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        str(FULL_MP4)
    ]
    subprocess.run(cmd, check=True)
    probe = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(FULL_MP4)],
        text=True
    ).strip()
    dur_m = float(probe) / 60.0
    print(f"🎉 Full Story Video complete: {float(probe):.1f}s ({dur_m:.2f} mins) -> {FULL_MP4}")

if __name__ == "__main__":
    render_trailer()
    render_full_story()
