#!/usr/bin/env python3
"""
Convert character alignment from ElevenLabs into high-impact word-by-word synced ASS captions.
"""

import json
from pathlib import Path

ALIGN_PATH = Path("assets/fistfight_journal/alignment_fistfight.json")
ASS_PATH = Path("assets/fistfight_journal/captions_fistfight.ass")

def sec_to_ass(s):
    h = int(s // 3600)
    m = int((s % 3600) // 60)
    sec = s % 60
    return f"{h}:{m:02d}:{sec:05.2f}"

def main():
    with open(ALIGN_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    chars = data["alignment"]["characters"]
    starts = data["alignment"]["character_start_times_seconds"]
    ends = data["alignment"]["character_end_times_seconds"]

    # Reconstruct words
    words = []
    curr_word = ""
    w_start = None
    w_end = None

    for c, s, e in zip(chars, starts, ends):
        if c == " ":
            if curr_word:
                words.append((curr_word, w_start, w_end))
                curr_word = ""
                w_start = None
        else:
            if w_start is None:
                w_start = s
            curr_word += c
            w_end = e

    if curr_word:
        words.append((curr_word, w_start, w_end))

    # Chunk words into 2-4 words per line for TikTok readability
    chunks = []
    curr = []
    for item in words:
        w, s, e = item
        curr.append(item)
        if len(curr) >= 3 or w.endswith((".", "!", "?", ",")):
            chunks.append(curr)
            curr = []
    if curr:
        chunks.append(curr)

    lines = [
        "[Script Info]",
        "Title: Sock Demon Supply Fistfight Journal Captions",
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
        "Style: HighlightYellow,Liberation Sans,68,&H0024E5FF,&H00000000,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,7,4,2,40,40,620,1",
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"
    ]

    for chunk in chunks:
        start_time = chunk[0][1]
        end_time = chunk[-1][2]
        text = " ".join([w[0] for w in chunk]).upper()
        text = " ".join(text.split())
        lines.append(f"Dialogue: 0,{sec_to_ass(start_time)},{sec_to_ass(end_time)},DefaultTikTok,,0,0,0,,{text}")

    ASS_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated {len(chunks)} caption lines in {ASS_PATH}")

if __name__ == "__main__":
    main()
