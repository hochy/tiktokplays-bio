#!/usr/bin/env python3
"""
Generate audio and word-chunked ASS subtitles for all 3 Hunger Games campaign videos
using edge-tts CLI and VTT-to-ASS chunking.
100% reliable, zero external API issues.
"""

import re
import subprocess
from pathlib import Path

WORKSPACE = Path("/home/jeremy/Documents/antigravity/keen-rutherford")
HG_DIR = WORKSPACE / "assets/hunger_games"
HG_DIR.mkdir(parents=True, exist_ok=True)

EDGE_TTS_BIN = WORKSPACE / "toolkit/venv/bin/edge-tts"

SCRIPTS = {
    "video1_lore": {
        "title": "Why President Snow Feared Haymitch Abernathy",
        "audio": HG_DIR / "vo_video1_lore.mp3",
        "vtt": HG_DIR / "vo_video1_lore.vtt",
        "ass": HG_DIR / "sub_video1_lore.ass",
        "voice": "en-US-ChristopherNeural",
        "rate": "+4%",
        "text": (
            "Everyone thinks Katniss Everdeen was the first person to humiliate President Snow. "
            "But 24 years before Katniss ever touched a beau, sixteen-year-old Haymitch Abernathy broke the Capitol on live television. "
            "For the 50th Hunger Games, the Second Quarter Quell, the Capitol reaped 48 children instead of 24, double the slaughter. "
            "Haymitch was tossed into an arena disguised as paradise, where every mountain stream was pure poison and carnivorous squirrels hunted in packs. "
            "At the climax, only Haymitch and a Career tribute named Silka remained. "
            "Severely wounded and backed against a sheer cliff, Haymitch realized something the Gamemakers never intended: the cliff was the edge of the forcefield. "
            "When Silka hurled her battleaxe directly at his head, Haymitch ducked. "
            "The axe sailed into the abyss, struck the Capitol's forcefield, and bounced straight back, striking Silka in the chest. "
            "Haymitch didn't just win. He turned the Capitol's own barrier against them in front of millions. "
            "Two weeks later, President Snow had Haymitch's mother, younger brother, and girlfriend murdered in retribution. "
            "Snow couldn't execute a living Victor, so he killed everything Haymitch loved. "
            "In Sunrise on the Reaping, we finally witness the story of the boy who shattered Snow's ego before the Mockingjay was ever born."
        )
    },
    "video2_arena": {
        "title": "The Deadliest Arena in Panem History: The 50th Quarter Quell",
        "audio": HG_DIR / "vo_video2_arena.mp3",
        "vtt": HG_DIR / "vo_video2_arena.vtt",
        "ass": HG_DIR / "sub_video2_arena.ass",
        "voice": "en-US-ChristopherNeural",
        "rate": "+4%",
        "text": (
            "The Capitol designed the Second Quarter Quell arena to look like paradise. "
            "But in reality, it was the most sinister psychological slaughterhouse in Panem history. "
            "For the 50th Hunger Games, 48 tributes were sent into a breathtaking valley with snow-capped mountains, crystal-clear streams, and rolling meadows. "
            "But the moment the gong sounded, the tributes realized the sick trick. "
            "The sweet-smelling flowers were laced with paralytic nerve gas. "
            "The crystal-clear rivers were liquid alkali that burned through human flesh in seconds. "
            "Golden butterfly swarms attacked with flesh-eating stingers, and carnivorous squirrels ripped tributes apart before they could even draw a weapon. "
            "Within the first 48 hours, over half the tributes were dead, without ever seeing another player. The arena itself was executing them. "
            "And in the center of it all was a towering active volcano, raining suffocating ash and poisonous fumes that forced the surviving tributes into a deadly perimeter ring. "
            "Suzanne Collins crafted the 50th Games to prove one terrifying Capitol rule: the more beautiful the illusion, the more lethal the trap. "
            "This is why Sunrise on the Reaping is going to be the most intense Hunger Games movie yet."
        )
    },
    "video3_parallels": {
        "title": "Young Snow vs Young Haymitch: The Genesis of Rebellion",
        "audio": HG_DIR / "vo_video3_parallels.mp3",
        "vtt": HG_DIR / "vo_video3_parallels.vtt",
        "ass": HG_DIR / "sub_video3_parallels.ass",
        "voice": "en-US-ChristopherNeural",
        "rate": "+4%",
        "text": (
            "Forty years before the Mockingjay rose, two young men shaped the destiny of Panem. "
            "And neither of them was Katniss Everdeen. "
            "At age eighteen, Coriolanus Snow was an impoverished Capitol student fighting to restore his family's name. "
            "In the 10th Hunger Games, he learned that control is maintained through ruthlessness, poison, and spectacle. His mantra became law: Snow lands on top. "
            "Forty years later, sixteen-year-old Haymitch Abernathy was dragged out of the coal mines of District 12 into the Second Quarter Quell. "
            "Facing double the tributes and an arena designed to execute him, Haymitch refused to play by Snow's rules. "
            "He weaponized the Capitol's own forcefield to claim victory. "
            "Snow was the architect of fear. Haymitch was the living proof that the Capitol's armor has cracks. "
            "When Sunrise on the Reaping hits the big screen, we finally see these two titans collide. "
            "Who are you rooting for: the tyrant who built the system, or the victor who exposed it?"
        )
    }
}

def generate_speech_and_vtt():
    for key, data in SCRIPTS.items():
        print(f"Generating TTS + VTT for {key} ({data['title']})...")
        cmd = [
            str(EDGE_TTS_BIN),
            "--voice", data["voice"],
            "--rate", data["rate"],
            "--text", data["text"],
            "--write-media", str(data["audio"]),
            "--write-subtitles", str(data["vtt"])
        ]
        subprocess.check_call(cmd)
        print(f"Saved audio: {data['audio']}")
        print(f"Saved VTT: {data['vtt']}")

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

def vtt_to_ass():
    for key, data in SCRIPTS.items():
        vtt_text = data["vtt"].read_text(encoding="utf-8")
        blocks = re.findall(r'(\d{2}:\d{2}:\d{2}[,\.]\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2}[,\.]\d{3})\s*\n(.*?)(?=\n\n|\Z)', vtt_text, re.DOTALL)

        lines = [
            "[Script Info]",
            f"Title: {data['title']}",
            "ScriptType: v4.00+",
            "WrapStyle: 0",
            "ScaledBorderAndShadow: yes",
            "YCbCr Matrix: TV.601",
            "PlayResX: 1080",
            "PlayResY: 1920",
            "",
            "[V4+ Styles]",
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
            # High-retention TikTok yellow/gold caption style in safe zone (MarginV: 620)
            "Style: TikTokViral,Liberation Sans,66,&H0000FFFF,&H00000000,&H00000000,&HA0000000,-1,0,0,0,100,100,0,0,1,8,4,2,40,40,620,1",
            "",
            "[Events]",
            "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"
        ]

        for start_str, end_str, caption_text in blocks:
            start_sec = parse_time(start_str)
            end_sec = parse_time(end_str)
            # Remove any HTML tags from VTT and ensure BOW is displayed
            caption_clean = re.sub(r'<[^>]+>', '', caption_text).strip()
            caption_clean = re.sub(r'\bbeau\b', 'bow', caption_clean, flags=re.IGNORECASE)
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

        data["ass"].write_text("\n".join(lines), encoding="utf-8")
        print(f"Generated ASS for {key}: {data['ass']} ({len(lines)-15} captions)")

def main():
    print("Generating speech and subtitle streams via edge-tts...")
    generate_speech_and_vtt()
    print("\nConverting VTT to chunked ASS subtitles...")
    vtt_to_ass()
    print("\nAudio and ASS subtitles generation complete!")

if __name__ == "__main__":
    main()
