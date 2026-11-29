#!/usr/bin/env python3
import asyncio
import edge_tts
from pathlib import Path
from faster_whisper import WhisperModel

WORKSPACE = Path("/home/jeremy/Documents/antigravity/keen-rutherford")
OUT_DIR = WORKSPACE / "assets/face_towel"
OUT_DIR.mkdir(parents=True, exist_ok=True)

AUDIO_PATH = OUT_DIR / "face_towel_viral_female_voiceover.mp3"
ASS_PATH = OUT_DIR / "face_towel_viral_captions.ass"

SCRIPT_TEXT = (
    "I honestly thought buying disposable face towels was the biggest TikTok Shop scam, until my esthetician called me out. "
    "She asked me, how often do you actually wash that bathroom towel? "
    "And let's be real, it wasn't every single day. "
    "She said drying clean skin with a damp towel is the number one reason people struggle with stubborn breakouts and damaged skin barriers. "
    "So I finally tested these USTEL wall-mounted towels. "
    "Most brands send you a tiny cardboard box of fifty that gets soaked and ruined on your bathroom counter. "
    "These actually hang right on your wall hook, and you get one hundred and sixty-eight sheets in one pack. "
    "Look at the actual fabric. "
    "One side has this micro-pearl texture that grabs leftover dirt, cleanser, and makeup in one swipe. "
    "The flip side is baby-soft velvet for pat drying. "
    "Zero lint, zero fragrance, and it never leaves fuzz behind. "
    "It's ultra-thick six-hundred gram cotton, literally doesn't rip even when completely soaked. "
    "And once you're done drying, don't throw it out, use it to wipe down your sink and faucet spotless. "
    "Standard brand-name ones charge almost twenty dollars for only fifty wipes. "
    "This giant one hundred and sixty-eight pack is on flash sale right now under ten bucks. "
    "I linked the official seller right down here in the orange cart before the deal ends."
)

async def generate_speech():
    voice = "en-US-AvaNeural"
    print(f"Generating TTS using {voice} at natural conversational pacing...")
    communicate = edge_tts.Communicate(SCRIPT_TEXT, voice, rate="+2%")
    await communicate.save(str(AUDIO_PATH))
    print(f"Saved audio to: {AUDIO_PATH}")

def sec_to_ass(s):
    h = int(s // 3600)
    m = int((s % 3600) // 60)
    sec = s % 60
    return f"{h}:{m:02d}:{sec:05.2f}"

def align_and_generate_captions():
    print("Transcribing and extracting exact word-level timestamps...")
    model = WhisperModel("base.en", device="cpu", compute_type="int8")
    segments, info = model.transcribe(str(AUDIO_PATH), word_timestamps=True)

    words = []
    print(f"Audio duration: {info.duration:.2f} seconds")

    for segment in segments:
        print(f"[{segment.start:.2f}s -> {segment.end:.2f}s] {segment.text}")
        for w in segment.words:
            words.append((w.word.strip(), w.start, w.end))

    # Generate ASS subtitle file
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
        "Style: DefaultTikTok,Liberation Sans,72,&H00FFFFFF,&H00000000,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,8,4,2,40,40,650,1",
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"
    ]

    for chunk in chunks:
        start_time = chunk[0][1]
        end_time = chunk[-1][2]
        text = " ".join([w[0] for w in chunk]).upper()
        lines.append(f"Dialogue: 0,{sec_to_ass(start_time)},{sec_to_ass(end_time)},DefaultTikTok,,0,0,0,,{text}")

    ASS_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"ASS captions generated at: {ASS_PATH}")

def main():
    asyncio.run(generate_speech())
    align_and_generate_captions()

if __name__ == "__main__":
    main()
