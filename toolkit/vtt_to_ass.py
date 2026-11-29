#!/usr/bin/env python3
"""
Convert VTT sentence subtitles into high-retention 2-3 word chunked ASS captions.
"""

import re
from pathlib import Path

VTT_PATH = Path("assets/fistfight_journal/captions_local.vtt")
ASS_PATH = Path("assets/fistfight_journal/captions_local.ass")

def parse_time(t_str):
    # Format: HH:MM:SS,mmm or HH:MM:SS.mmm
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

def main():
    text = VTT_PATH.read_text(encoding="utf-8")
    blocks = re.findall(r'(\d{2}:\d{2}:\d{2}[,\.]\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2}[,\.]\d{3})\s*\n(.*?)(?=\n\n|\Z)', text, re.DOTALL)

    lines = [
        "[Script Info]",
        "Title: TikTok Compliant Captions",
        "ScriptType: v4.00+",
        "WrapStyle: 0",
        "ScaledBorderAndShadow: yes",
        "YCbCr Matrix: TV.601",
        "PlayResX: 1080",
        "PlayResY: 1920",
        "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        "Style: DefaultTikTok,Liberation Sans,68,&H00FFFFFF,&H00000000,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,7,4,2,40,40,620,1",
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"
    ]

    for start_str, end_str, caption_text in blocks:
        start_sec = parse_time(start_str)
        end_sec = parse_time(end_str)
        words = caption_text.strip().split()
        
        # Sub-divide sentence duration evenly across 2-3 word chunks
        chunk_size = 3
        chunks = [words[i:i + chunk_size] for i in range(0, len(words), chunk_size)]
        total_chunks = len(chunks)
        chunk_dur = (end_sec - start_sec) / total_chunks

        for idx, chunk in enumerate(chunks):
            c_start = start_sec + idx * chunk_dur
            c_end = start_sec + (idx + 1) * chunk_dur
            chunk_text = " ".join(chunk).upper()
            lines.append(f"Dialogue: 0,{sec_to_ass(c_start)},{sec_to_ass(c_end)},DefaultTikTok,,0,0,0,,{chunk_text}")

    ASS_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {len(lines) - 15} chunked captions to {ASS_PATH}")

if __name__ == "__main__":
    main()
