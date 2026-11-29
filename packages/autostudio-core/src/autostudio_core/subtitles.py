"""ASS subtitle generation engine (VTT and word-alignment to styled ASS)."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable, Optional

CAPTION_STYLES: dict[str, dict[str, str]] = {
    "white_shadow": {
        "name": "StyleWhiteShadow",
        "label": "CLEAN WHITE + DEEP SHADOW",
        "style_def": "Style: StyleWhiteShadow,Liberation Sans,62,&H00FFFFFF,&H00000000,&H00000000,&HFF000000,-1,0,0,0,100,100,0,0,1,6,5,2,40,40,780,1",
    },
    "yellow": {
        "name": "StyleYellow",
        "label": "CLASSIC TIKTOK YELLOW",
        "style_def": "Style: StyleYellow,Liberation Sans,62,&H0000FFFF,&H00000000,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,5.5,2,2,40,40,780,1",
    },
    "green": {
        "name": "StyleGreen",
        "label": "HORMOZI NEON GREEN",
        "style_def": "Style: StyleGreen,Liberation Sans,62,&H0032FF7E,&H00000000,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,5.5,2,2,40,40,780,1",
    },
    "box": {
        "name": "StyleBoxPill",
        "label": "TRANSLUCENT BOXED PILL",
        "style_def": "Style: StyleBoxPill,Liberation Sans,58,&H00FFFFFF,&H00000000,&H00000000,&HD0000000,-1,0,0,0,100,100,0,0,3,16,0,2,40,40,780,1",
    },
}

LONGFORM_STYLE_DEF = (
    "Style: FullDefault,Liberation Sans,52,&H00FFFFFF,&H00000000,&H00000000,&H90000000,"
    "-1,0,0,0,100,100,0,0,1,5,2,2,100,100,85,1"
)
CHAPTER_TITLE_STYLE_DEF = (
    "Style: ChapterTitle,Liberation Sans,58,&H0000E5FF,&H00000000,&H00000000,&H90000000,"
    "-1,0,0,0,100,100,0,0,1,6,3,8,100,100,70,1"
)
CTA_STYLE_DEF = (
    "Style: TrailerCTA,Liberation Sans,64,&H0000FFFF,&H00000000,&H00000000,&H90000000,"
    "-1,0,0,0,100,100,0,0,1,8,4,2,60,60,350,1"
)

_VTT_BLOCK_RE = re.compile(
    r"(\d{2}:\d{2}:\d{2}[,\.]\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2}[,\.]\d{3})\s*\n(.*?)(?=\n\n|\Z)",
    re.DOTALL,
)


def parse_timestamp(t_str: str) -> float:
    """Parse HH:MM:SS.mmm or HH:MM:SS,mmm into seconds."""
    parts = re.split(r"[:,\.]", t_str.strip())
    h, m, s, ms = int(parts[0]), int(parts[1]), int(parts[2]), int(parts[3])
    return h * 3600 + m * 60 + s + ms / 1000.0


def sec_to_ass(seconds: float) -> str:
    """Format seconds as ASS timestamp H:MM:SS.cc."""
    seconds = max(0.0, seconds)
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    sec = seconds % 60
    return f"{h}:{m:02d}:{sec:05.2f}"


def vtt_to_ass(
    vtt_path: str | Path,
    ass_path: str | Path,
    style_key: str = "white_shadow",
    chunk_size: int = 3,
    orientation: str = "vertical",
    uppercase: bool = True,
    cta_text: Optional[str] = None,
    cta_duration: float = 15.0,
) -> int:
    """Convert a VTT file into chunked ASS captions. Returns number of dialogue lines written."""
    vtt_text = Path(vtt_path).read_text(encoding="utf-8")
    blocks = _VTT_BLOCK_RE.findall(vtt_text)

    if orientation == "horizontal":
        play_x, play_y = 1920, 1080
        style_name = "FullDefault"
        style_defs = [LONGFORM_STYLE_DEF, CHAPTER_TITLE_STYLE_DEF]
    else:
        play_x, play_y = 1080, 1920
        style_info = CAPTION_STYLES.get(style_key, CAPTION_STYLES["white_shadow"])
        style_name = style_info["name"]
        style_defs = [style_info["style_def"]]
        if cta_text:
            style_defs.append(CTA_STYLE_DEF)

    header = [
        "[Script Info]",
        "Title: AutoStudio AI Captions",
        "ScriptType: v4.00+",
        "WrapStyle: 0",
        "ScaledBorderAndShadow: yes",
        "YCbCr Matrix: TV.601",
        f"PlayResX: {play_x}",
        f"PlayResY: {play_y}",
        "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        *style_defs,
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]

    dialogues: list[str] = []
    max_end = 0.0
    for start_str, end_str, caption_text in blocks:
        start_sec = parse_timestamp(start_str)
        end_sec = parse_timestamp(end_str)
        max_end = max(max_end, end_sec)
        words = caption_text.strip().split()
        if not words:
            continue

        chunks = [words[i : i + chunk_size] for i in range(0, len(words), chunk_size)]
        chunk_dur = (end_sec - start_sec) / len(chunks)
        for idx, chunk in enumerate(chunks):
            c_start = start_sec + idx * chunk_dur
            c_end = c_start + chunk_dur
            text = " ".join(chunk)
            if uppercase:
                text = text.upper()
            dialogues.append(
                f"Dialogue: 0,{sec_to_ass(c_start)},{sec_to_ass(c_end)},{style_name},,0,0,0,,{text}"
            )

    if cta_text and max_end > cta_duration and orientation == "vertical":
        cta_start = max_end - cta_duration
        dialogues.append(
            f"Dialogue: 1,{sec_to_ass(cta_start)},{sec_to_ass(max_end)},TrailerCTA,,0,0,0,,{{\\an8\\bord4\\fscx105\\fscy105}}{cta_text}"
        )

    out_path = Path(ass_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(header + dialogues) + "\n", encoding="utf-8")
    return len(dialogues)


def words_to_ass(
    words: Iterable[tuple[str, float, float]],
    ass_path: str | Path,
    style_key: str = "white_shadow",
    chunk_size: int = 3,
    uppercase: bool = True,
) -> int:
    """Convert word-level (word, start_sec, end_sec) tuples into styled ASS captions."""
    word_list = list(words)
    style_info = CAPTION_STYLES.get(style_key, CAPTION_STYLES["white_shadow"])

    header = [
        "[Script Info]",
        "Title: AutoStudio AI Word-Aligned Captions",
        "ScriptType: v4.00+",
        "WrapStyle: 0",
        "ScaledBorderAndShadow: yes",
        "YCbCr Matrix: TV.601",
        "PlayResX: 1080",
        "PlayResY: 1920",
        "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        style_info["style_def"],
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]

    dialogues: list[str] = []
    for i in range(0, len(word_list), chunk_size):
        group = word_list[i : i + chunk_size]
        start_sec = group[0][1]
        end_sec = group[-1][2]
        text = " ".join(w[0] for w in group)
        if uppercase:
            text = text.upper()
        dialogues.append(
            f"Dialogue: 0,{sec_to_ass(start_sec)},{sec_to_ass(end_sec)},{style_info['name']},,0,0,0,,{text}"
        )

    out_path = Path(ass_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(header + dialogues) + "\n", encoding="utf-8")
    return len(dialogues)
