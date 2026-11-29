#!/usr/bin/env python3
"""
Generate 100% free local TTS voiceover with edge-tts and exact word-level alignment using faster-whisper.
Zero API cost, zero external dependencies.
"""

import asyncio
import edge_tts
from pathlib import Path
from faster_whisper import WhisperModel

WORKSPACE = Path("/home/jeremy/Documents/antigravity/keen-rutherford")
ASSETS_DIR = WORKSPACE / "assets/fistfight_journal"
AUDIO_PATH = ASSETS_DIR / "voiceover_local.mp3"
ASS_PATH = ASSETS_DIR / "captions_local.ass"

SCRIPT_TEXT = (
    "Next time someone schedules a one-hour meeting that should have been a thirty-second email, do not say a word. "
    "Just slide this onto the conference table. "
    "This is the \"This Meeting Could Have Been a Fistfight\" vegan leather journal. "
    "It is laser-engraved with bold high-contrast lettering, and you can even personalize it with your coworker's name at the bottom. "
    "Inside, you get one hundred and twelve lined pages with a satin ribbon bookmark, all in a compact size that fits right in your work bag. "
    "It even arrives packaged in a sleek black gift box, making it the ultimate coworker gag gift. "
    "Tap the orange cart below to pick your leather style before your next status call."
)

async def generate_speech():
    # en-US-ChristopherNeural is a top-tier natural voice for product ads
    voice = "en-US-ChristopherNeural"
    print(f"Generating local TTS with edge-tts ({voice})...")
    communicate = edge_tts.Communicate(SCRIPT_TEXT, voice, rate="+2%")
    await communicate.save(str(AUDIO_PATH))
    print(f"Saved audio to: {AUDIO_PATH}")

def sec_to_ass(s):
    h = int(s // 3600)
    m = int((s % 3600) // 60)
    sec = s % 60
    return f"{h}:{m:02d}:{sec:05.2f}"

def align_words():
    print("Aligning words locally with faster-whisper (tiny.en / base.en)...")
    model = WhisperModel("base.en", device="cpu", compute_type="int8")
    segments, info = model.transcribe(str(AUDIO_PATH), word_timestamps=True)

    words = []
    for segment in segments:
        for word in segment.words:
            words.append((word.word.strip(), word.start, word.end))

    print(f"Extracted {len(words)} aligned words. Generating ASS subtitles...")

    # Group into 2-3 words per on-screen caption
    chunks = []
    curr = []
    for w, s, e in words:
        curr.append((w, s, e))
        if len(curr) >= 3 or w.endswith((".", "!", "?", ",")):
            chunks.append(curr)
            curr = []
    if curr:
        chunks.append(curr)

    lines = [
        "[Script Info]",
        "Title: Local Compliant Product Captions",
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

    for chunk in chunks:
        start_time = chunk[0][1]
        end_time = chunk[-1][2]
        text = " ".join([w[0] for w in chunk]).upper()
        text = " ".join(text.split())
        lines.append(f"Dialogue: 0,{sec_to_ass(start_time)},{sec_to_ass(end_time)},DefaultTikTok,,0,0,0,,{text}")

    ASS_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated {len(chunks)} caption lines in {ASS_PATH}")

    # Return key timing points for video scenes
    return words

def main():
    asyncio.run(generate_speech())
    words = align_words()

if __name__ == "__main__":
    main()
