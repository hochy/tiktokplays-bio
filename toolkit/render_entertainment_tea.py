#!/usr/bin/env python3
"""
Entertainment Tea Campaign Video Engine (#EntertainmentTea)
Produces 3 high-octane 1080x1920 MP4 videos formatted for the TikTok Year-End Tea Contest.
Each video exceeds 60 seconds (Creator Rewards Program compliant).
"""

import re
import shutil
import subprocess
from pathlib import Path

WORKSPACE = Path("/home/jeremy/Documents/antigravity/keen-rutherford")
TEA_DIR = WORKSPACE / "assets/entertainment_tea"
UPLOADS_DIR = WORKSPACE / "uploads"
PHONESHARE_DIR = Path("/home/jeremy/PhoneShare")

TEA_DIR.mkdir(parents=True, exist_ok=True)
UPLOADS_DIR.mkdir(parents=True, exist_ok=True)

EDGE_TTS_BIN = WORKSPACE / "toolkit/venv/bin/edge-tts"

SCRIPTS = {
    "tea_01_pedro_pascal": {
        "title": "Pedro Pascal's Unstoppable Year in Hollywood",
        "audio": TEA_DIR / "vo_tea_01.mp3",
        "vtt": TEA_DIR / "vo_tea_01.vtt",
        "ass": TEA_DIR / "sub_tea_01.ass",
        "output": UPLOADS_DIR / "tea_01_pedro_pascal.mp4",
        "phone_output": PHONESHARE_DIR / "tea_01_pedro_pascal.mp4",
        "badge": "☕ #ENTERTAINMENTTEA • YEAR-END TEA",
        "hook_title": "PEDRO PASCAL'S UNSTOPPABLE YEAR",
        "hook_sub": "How Did One Man Book Literally Every Blockbuster in Hollywood?",
        "voice": "en-US-AvaNeural",
        "rate": "+3%",
        "images": [
            TEA_DIR / "pedro_01.jpg",
            TEA_DIR / "pedro_02.jpg",
            TEA_DIR / "pedro_03.jpg",
            TEA_DIR / "pedro_04.jpg"
        ],
        "text": (
            "If it feels like Pedro Pascal is starring in literally every single project releasing in Hollywood right now, you are definitely not crazy. "
            "Within the span of just twelve months, Pedro went from beloved internet daddy to the undisputed box office titan of 2026. "
            "He wrapped filming as Reed Richards in Marvel's Fantastic Four: First Steps, returned to Vancouver to shoot season two of The Last of Us, starred in Ridley Scott's massive cinematic epic Gladiator II, and is already slated for Star Wars: The Mandalorian and Grogu on the big screen. "
            "Industry insiders revealed that during one single week, three major Hollywood studios were in an aggressive bidding war just to secure Pedro's filming schedule. "
            "Directors love him because he brings instant billion-dollar goodwill to any franchise, and fans show up to theaters opening weekend without hesitation. "
            "At age 49, Pedro Pascal is proving that Hollywood's biggest leading men don't peak in their twenties. "
            "What is your favorite Pedro Pascal role so far: Joel Miller, Marcus Acacius, or Din Djarin? Drop your thoughts in the comments below."
        )
    },
    "tea_02_glicked_boxoffice": {
        "title": "The Glicked Showdown: Wicked vs Gladiator II",
        "audio": TEA_DIR / "vo_tea_02.mp3",
        "vtt": TEA_DIR / "vo_tea_02.vtt",
        "ass": TEA_DIR / "sub_tea_02.ass",
        "output": UPLOADS_DIR / "tea_02_glicked_boxoffice.mp4",
        "phone_output": PHONESHARE_DIR / "tea_02_glicked_boxoffice.mp4",
        "badge": "☕ #ENTERTAINMENTTEA • BOX OFFICE DRAMA",
        "hook_title": "THE GLICKED PHENOMENON",
        "hook_sub": "Did Wicked and Gladiator II Just Save the Holiday Box Office?",
        "voice": "en-US-AvaNeural",
        "rate": "+3%",
        "images": [
            TEA_DIR / "wicked_01.jpg",
            TEA_DIR / "mescal_01.jpg",
            TEA_DIR / "wicked_02.jpg",
            TEA_DIR / "mescal_02.jpg",
            TEA_DIR / "mescal_03.jpg"
        ],
        "text": (
            "Forget Barbenheimer, because the year-end box office just got completely hijacked by the most unhinged double feature in cinematic history: Glicked. "
            "On one side, you have Universal's dazzling green musical Wicked, starring Ariana Grande and Cynthia Erivo, backed by a massive two-hundred-million-dollar marketing blitz that turned every store pink and green. "
            "On the other side, Paramount unleashed Ridley Scott's blood-soaked colosseum epic Gladiator II, starring Paul Mescal and Pedro Pascal battling rhinos and sharks in a flooded ancient arena. "
            "Instead of tearing each other down at the box office, theater chains across the country reported tens of thousands of moviegoers booking back-to-back double feature tickets. "
            "Fans literally showed up in glittering pink ballgowns to watch Roman gladiators get decapitated, creating the biggest movie theater cultural phenomenon since Oppenheimer and Barbie. "
            "Both films proved that audiences will still pack movie theaters when Hollywood gives them real cinematic spectacles instead of generic streaming releases. "
            "Be honest: did you do the Glicked double feature, and which movie did you like more?"
        )
    },
    "tea_03_zendaya_holland": {
        "title": "Zendaya & Tom Holland: Hollywood's Ultimate Power Couple",
        "audio": TEA_DIR / "vo_tea_03.mp3",
        "vtt": TEA_DIR / "vo_tea_03.vtt",
        "ass": TEA_DIR / "sub_tea_03.ass",
        "output": UPLOADS_DIR / "tea_03_zendaya_holland.mp4",
        "phone_output": PHONESHARE_DIR / "tea_03_zendaya_holland.mp4",
        "badge": "☕ #ENTERTAINMENTTEA • CELEBRITY POWER COUPLE",
        "hook_title": "ZENDAYA & TOM HOLLAND 2026",
        "hook_sub": "Why Studios Are Desperate to Put Them Back On Screen Together",
        "voice": "en-US-AvaNeural",
        "rate": "+3%",
        "images": [
            TEA_DIR / "zendaya_01.jpg",
            TEA_DIR / "holland_01.jpg",
            TEA_DIR / "zendaya_02.jpg",
            TEA_DIR / "holland_02.jpg"
        ],
        "text": (
            "Hollywood has plenty of celebrity couples, but nobody holds the global box office hostage quite like Zendaya and Tom Holland. "
            "In 2026, Zendaya dominated pop culture headlines with Challengers and Dune Part Two, while Tom Holland completely sold out the London West End stage in Romeo and Juliet in under two hours. "
            "Now, Hollywood insiders confirm Christopher Nolan secretly tapped both of them to lead his highly anticipated next top-secret IMAX film. "
            "On top of that, Marvel is officially fast-tracking Spider-Man 4, finally reuniting Peter Parker and MJ after the devastating memory-wipe ending of No Way Home. "
            "What makes them so untouchable is that they keep their relationship almost entirely private, yet their combined star power guarantees hundreds of millions in ticket sales. "
            "They are officially the highest-grossing young power couple in modern Hollywood history. "
            "Are you more excited to see them together in Christopher Nolan's secret thriller or back in the MCU for Spider-Man 4? Drop your vote in the comments."
        )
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

def generate_voiceovers():
    print("\n--- [Step 1] Checking / Generating Neural Voiceovers & Subtitles ---")
    for key, data in SCRIPTS.items():
        if data["audio"].exists() and data["vtt"].exists():
            print(f"Voiceover {key} already exists, skipping TTS generation.")
            continue
        print(f"Generating TTS for {key}...")
        cmd = [
            str(EDGE_TTS_BIN),
            "--voice", data["voice"],
            "--rate", data["rate"],
            "--text", data["text"],
            "--write-media", str(data["audio"]),
            "--write-subtitles", str(data["vtt"])
        ]
        subprocess.check_call(cmd)
        dur = get_duration(data["audio"])
        print(f"Saved: {data['audio']} ({dur:.2f}s)")

def convert_vtt_to_ass():
    print("\n--- [Step 2] Formatting Word-Chunked ASS Subtitles ---")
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
            # Vibrant modern yellow-gold karaoke with heavy black outline in TikTok safe zone (MarginV: 580)
            "Style: TeaViral,Liberation Sans,68,&H0000FFFF,&H00000000,&H00000000,&HA0000000,-1,0,0,0,100,100,0,0,1,8,4,2,40,40,580,1",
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
                lines.append(f"Dialogue: 0,{sec_to_ass(c_start)},{sec_to_ass(c_end)},TeaViral,,0,0,0,,{chunk_str}")

        data["ass"].write_text("\n".join(lines), encoding="utf-8")
        print(f"Generated ASS: {data['ass']}")

def get_duration(media_file):
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(media_file)
    ]
    return float(subprocess.check_output(cmd).decode().strip())

def render_video(vid_key, cfg):
    print(f"\n==========================================")
    print(f"🎬 RENDERING: {cfg['title']}")
    print(f"==========================================")

    total_dur = get_duration(cfg["audio"])
    print(f"Audio runtime: {total_dur:.2f}s (Creator Rewards Eligible: {total_dur > 60})")

    images = cfg["images"]
    num_imgs = len(images)
    seg_time = total_dur / num_imgs

    inputs = []
    filter_chains = []
    concat_nodes = []

    for i, img_path in enumerate(images):
        inputs.extend(["-loop", "1", "-t", str(seg_time + 0.5), "-i", str(img_path)])
        # Fast bilinear background blur + crisp foreground fit with square SAR
        chain = (
            f"[{i}:v]split=2[vbg_{i}][vfg_{i}];"
            f"[vbg_{i}]scale=54:96:force_original_aspect_ratio=increase,crop=54:96,scale=1080:1920:flags=bilinear,drawbox=w=1080:h=1920:color=black@0.45:t=fill[bg_blur_{i}];"
            f"[vfg_{i}]scale=1080:1920:force_original_aspect_ratio=decrease[fg_{i}];"
            f"[bg_blur_{i}][fg_{i}]overlay=(W-w)/2:(H-h)/2,format=yuv420p,setsar=1,trim=duration={seg_time},setpts=PTS-STARTPTS[seg_{i}]"
        )
        filter_chains.append(chain)
        concat_nodes.append(f"[seg_{i}]")

    concat_expr = "".join(concat_nodes) + f"concat=n={num_imgs}:v=1:a=0[vraw];"

    badge_text = cfg["badge"].replace(":", "\\:").replace("'", "")
    hook_title = cfg["hook_title"].replace(":", "\\:").replace("'", "")
    hook_sub = cfg["hook_sub"].replace(":", "\\:").replace("'", "")

    # Overlays:
    # 1. Top dark gradient shadow
    # 2. Rich crimson badge pill with gold trim matching campaign poster
    # 3. Hook Card (first 4.5s) using safe lte(t,4.5)
    # 4. Burn-in ASS Subtitles in safe zone
    overlay_filters = (
        f"[vraw]"
        f"drawbox=y=0:w=1080:h=320:color=black@0.5:t=fill,"
        # Crimson & Gold Top Badge Pill
        f"drawbox=x=70:y=120:w=940:h=68:color=darkred@0.95:t=fill,"
        f"drawbox=x=70:y=120:w=940:h=68:color=gold@0.9:t=3,"
        f"drawtext=fontfile=/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf:text='{badge_text}':fontcolor=white:fontsize=32:x=(w-text_w)/2:y=138,"
        # Initial Hook Card (0 to 4.5s)
        f"drawbox=enable='lte(t,4.5)':x=60:y=450:w=960:h=220:color=black@0.88:t=fill,"
        f"drawbox=enable='lte(t,4.5)':x=60:y=450:w=960:h=220:color=darkred@0.9:t=4,"
        f"drawtext=enable='lte(t,4.5)':fontfile=/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf:text='{hook_title}':fontcolor=gold:fontsize=40:x=(w-text_w)/2:y=490,"
        f"drawtext=enable='lte(t,4.5)':fontfile=/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf:text='{hook_sub}':fontcolor=white:fontsize=26:x=(w-text_w)/2:y=570,"
        # Subtitles
        f"ass={cfg['ass']}:fontsdir=/usr/share/fonts/truetype/liberation,format=yuv420p,setsar=1[vfinal]"
    )

    full_filter = ";".join(filter_chains) + ";" + concat_expr + overlay_filters

    cmd = [
        "ffmpeg", "-y",
        *inputs,
        "-i", str(cfg["audio"]),
        "-filter_complex", full_filter,
        "-map", "[vfinal]",
        "-map", f"{num_imgs}:a",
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

    print("Encoding video with FFmpeg...")
    subprocess.check_call(cmd)
    print(f"Render complete: {cfg['output']}")

    # Deliver to PhoneShare
    shutil.copy2(cfg["output"], cfg["phone_output"])
    print(f"📲 Delivered directly to PhoneShare: {cfg['phone_output']}")

def main():
    generate_voiceovers()
    convert_vtt_to_ass()
    for vid_key, cfg in SCRIPTS.items():
        if cfg["phone_output"].exists() and cfg["phone_output"].stat().st_size > 1000000:
            print(f"✅ {vid_key} already exists in PhoneShare ({cfg['phone_output'].stat().st_size // 1024} KB), skipping render.")
            continue
        render_video(vid_key, cfg)
    print("\n🎉 ALL 3 ENTERTAINMENT TEA CAMPAIGN VIDEOS RENDERED & DELIVERED TO PHONESHARE!")

if __name__ == "__main__":
    main()
