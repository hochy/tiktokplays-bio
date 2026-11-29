#!/usr/bin/env python3
"""
Entertainment Tea Campaign Video Engine - Batch 2 (#EntertainmentTea)
Produces 3 high-octane 1080x1920 MP4 videos formatted for the TikTok Year-End Tea Contest.
Each video exceeds 60 seconds (Creator Rewards Program compliant).
Optimized pipeline with pre-composited 1080x1920 slides for rapid rendering.
"""

import os
import re
import shutil
import subprocess
from pathlib import Path
from PIL import Image, ImageFilter, ImageEnhance

WORKSPACE = Path("/home/jeremy/Documents/antigravity/keen-rutherford")
TEA_DIR = WORKSPACE / "assets/entertainment_tea"
UPLOADS_DIR = WORKSPACE / "uploads"
PHONESHARE_DIR = Path("/home/jeremy/PhoneShare")

TEA_DIR.mkdir(parents=True, exist_ok=True)
UPLOADS_DIR.mkdir(parents=True, exist_ok=True)

EDGE_TTS_BIN = WORKSPACE / "toolkit/venv/bin/edge-tts"

SCRIPTS = {
    "tea_04_nolan_secret_movie": {
        "title": "Christopher Nolan's Secret 2026 IMAX Thriller",
        "audio": TEA_DIR / "vo_tea_04.mp3",
        "vtt": TEA_DIR / "vo_tea_04.vtt",
        "ass": TEA_DIR / "sub_tea_04.ass",
        "output": UPLOADS_DIR / "tea_04_nolan_secret_movie.mp4",
        "phone_output": PHONESHARE_DIR / "tea_04_nolan_secret_movie.mp4",
        "badge": "☕ #ENTERTAINMENTTEA • TOP SECRET SCOOP",
        "hook_title": "NOLAN'S SECRET 2026 MOVIE",
        "hook_sub": "Why Hollywood's Biggest Stars Sprinted to Sign Blank Contracts",
        "voice": "en-US-AvaNeural",
        "rate": "+3%",
        "images": [
            TEA_DIR / "nolan_01.jpg",
            TEA_DIR / "damon_01.jpg",
            TEA_DIR / "holland_01.jpg",
            TEA_DIR / "zendaya_01.jpg",
            TEA_DIR / "hathaway_01.jpg",
            TEA_DIR / "nyongo_01.jpg"
        ],
        "text": (
            "Christopher Nolan is officially assembling the most stacked ensemble cast in modern cinema history for his next top-secret 2026 IMAX epic, and Hollywood is completely losing its mind. "
            "After Oppenheimer swept the Oscars and crossed nearly one billion dollars, Universal gave Nolan a blank check and absolute creative freedom. "
            "Matt Damon was the first to sign on, followed immediately by Tom Holland and Zendaya, marking the first time the real-life power couple will co-star outside the Spider-Man universe. "
            "Then, Nolan added Oscar-winner Anne Hathaway for their third collaboration together, alongside Lupita Nyong'o and Robert Pattinson. "
            "What makes this project insane is that none of the actors were even allowed to read the full script before signing their contracts. Instead, Nolan had them fly privately to his home office in Los Angeles just to read a single redacted copy under twenty-four-hour security surveillance. "
            "Rumors claim the plot ranges from a vintage 1920s vampire thriller to an elite helicopter espionage squad, but Nolan is keeping the mystery sealed tight until July 2026. "
            "Who are you most excited to see in Nolan's new masterpiece? Drop your theories in the comments below."
        )
    },
    "tea_05_rdj_doctor_doom": {
        "title": "Robert Downey Jr's Shocking $100M Doctor Doom Deal",
        "audio": TEA_DIR / "vo_tea_05.mp3",
        "vtt": TEA_DIR / "vo_tea_05.vtt",
        "ass": TEA_DIR / "sub_tea_05.ass",
        "output": UPLOADS_DIR / "tea_05_rdj_doctor_doom.mp4",
        "phone_output": PHONESHARE_DIR / "tea_05_rdj_doctor_doom.mp4",
        "badge": "☕ #ENTERTAINMENTTEA • MARVEL BOMBSHELL",
        "hook_title": "RDJ'S $100M DOCTOR DOOM CONTRACT",
        "hook_sub": "How Marvel Convinced Their Greatest Hero to Return as the Ultimate Villain",
        "voice": "en-US-AvaNeural",
        "rate": "+3%",
        "images": [
            TEA_DIR / "rdj_01.jpg",
            TEA_DIR / "russos_01.jpg",
            TEA_DIR / "doctor_doom_01.jpg",
            TEA_DIR / "avengers_01.jpg"
        ],
        "text": (
            "When Robert Downey Jr. walked onto the San Diego Comic-Con stage in a green cloak and pulled off the silver mask of Doctor Doom, the entire internet practically shattered. "
            "For five years, fans believed Tony Stark's sacrifice in Avengers: Endgame was the absolute end of his Marvel chapter. "
            "So how did Kevin Feige convince the biggest movie star on earth to return? The answer is over one hundred million dollars and total creative control. "
            "Industry contract leaks revealed that Marvel agreed to pay Downey significantly more than eighty million dollars for Avengers: Doomsday and Secret Wars, along with private jet travel, a personal trailer encampment, and dedicated security. "
            "On top of that, Downey made it an absolute requirement that Joe and Anthony Russo return to direct, securing them an additional eighty million dollar payday. "
            "Marvel abandoned their entire Kang the Conqueror storyline to pivot fully into Victor Von Doom, banking the entire future of the Marvel Cinematic Universe on RDJ's star power. "
            "Do you think turning Iron Man into Doctor Doom will save the MCU or ruin Tony Stark's legacy? Let me know in the comments."
        )
    },
    "tea_06_oscar_race_drama": {
        "title": "The Cutthroat 2026 Best Actor Oscar Showdown",
        "audio": TEA_DIR / "vo_tea_06.mp3",
        "vtt": TEA_DIR / "vo_tea_06.vtt",
        "ass": TEA_DIR / "sub_tea_06.ass",
        "output": UPLOADS_DIR / "tea_06_oscar_race_drama.mp4",
        "phone_output": PHONESHARE_DIR / "tea_06_oscar_race_drama.mp4",
        "badge": "☕ #ENTERTAINMENTTEA • OSCAR RACE DRAMA",
        "hook_title": "THE BRUTAL 2026 BEST ACTOR RACE",
        "hook_sub": "Why This Year's Academy Awards Is the Most Cutthroat Battle in Decades",
        "voice": "en-US-AvaNeural",
        "rate": "+3%",
        "images": [
            TEA_DIR / "chalamet_01.jpg",
            TEA_DIR / "dylan_01.jpg",
            TEA_DIR / "mescal_01.jpg",
            TEA_DIR / "brody_01.jpg",
            TEA_DIR / "brutalist_01.jpg",
            TEA_DIR / "domingo_01.jpg"
        ],
        "text": (
            "The 2026 awards season is shaping up to be the most vicious and unpredictable Best Actor Oscar showdown we have seen in over two decades. "
            "Leading the frontrunner pack is Timothée Chalamet as Bob Dylan in A Complete Unknown. Timothée spent five years training his voice and performed every single folk song live on set without lip-syncing, giving the Academy the exact kind of musical transformation they love to reward. "
            "Right behind him is Paul Mescal, who bulked up twenty pounds of muscle to deliver a fierce, emotionally gut-wrenching performance in Ridley Scott's Gladiator II. "
            "Meanwhile, festival critics are raving about Adrien Brody in the monumental three-and-a-half-hour immigrant drama The Brutalist, calling it the defining performance of his career since The Pianist. "
            "And never count out Colman Domingo, whose raw, heartbreaking work in prison theater drama Sing Sing has Hollywood insiders fighting for his historic Oscar win. "
            "With four generational actors giving career-best performances, Academy voters are completely divided. "
            "Who gets your vote for Best Actor: Timothée Chalamet, Paul Mescal, or Adrien Brody? Drop your pick in the comments."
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

def get_duration(media_file):
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(media_file)
    ]
    return float(subprocess.check_output(cmd).decode().strip())

def generate_voiceovers():
    print("\n--- [Step 1] Checking / Generating Neural Voiceovers & Subtitles ---")
    for key, data in SCRIPTS.items():
        if data["audio"].exists() and data["vtt"].exists() and data["audio"].stat().st_size > 50000:
            dur = get_duration(data["audio"])
            print(f"Voiceover {key} exists ({dur:.2f}s), skipping TTS generation.")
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

def prepare_slide(img_path, out_slide_path):
    if out_slide_path.exists() and out_slide_path.stat().st_size > 10000:
        return

    im = Image.open(img_path).convert('RGB')
    w, h = im.size
    target_w, target_h = 1080, 1920

    # 1. Background blur + darkening
    scale_bg = max(target_w / w, target_h / h)
    bg_w, bg_h = int(w * scale_bg), int(h * scale_bg)
    bg = im.resize((bg_w, bg_h), Image.Resampling.BILINEAR)
    left = (bg_w - target_w) // 2
    top = (bg_h - target_h) // 2
    bg = bg.crop((left, top, left + target_w, top + target_h))
    bg = bg.filter(ImageFilter.GaussianBlur(radius=28))
    bg = ImageEnhance.Brightness(bg).enhance(0.55)

    # 2. Crisp centered foreground
    scale_fg = min(target_w / w, target_h / h)
    fg_w, fg_h = int(w * scale_fg), int(h * scale_fg)
    fg = im.resize((fg_w, fg_h), Image.Resampling.LANCZOS)
    fg_left = (target_w - fg_w) // 2
    fg_top = (target_h - fg_h) // 2
    bg.paste(fg, (fg_left, fg_top))

    bg.save(out_slide_path, format="JPEG", quality=92)
    print(f"Pre-composited slide: {out_slide_path.name}")

def render_video(vid_key, cfg):
    print(f"\n==========================================")
    print(f"🎬 RENDERING: {cfg['title']}")
    print(f"==========================================")

    total_dur = get_duration(cfg["audio"])
    print(f"Audio runtime: {total_dur:.2f}s (Creator Rewards Eligible: {total_dur > 60})")

    images = cfg["images"]
    num_imgs = len(images)
    seg_time = total_dur / num_imgs

    # Pre-render slides
    slide_files = []
    for i, img_path in enumerate(images):
        slide_path = TEA_DIR / f"slide_{vid_key}_{i}.jpg"
        prepare_slide(img_path, slide_path)
        slide_files.append(slide_path)

    inputs = []
    filter_chains = []
    concat_nodes = []

    for i, slide in enumerate(slide_files):
        inputs.extend(["-loop", "1", "-t", str(seg_time + 0.1), "-framerate", "30", "-i", str(slide)])
        filter_chains.append(f"[{i}:v]trim=duration={seg_time},setpts=PTS-STARTPTS[seg_{i}]")
        concat_nodes.append(f"[seg_{i}]")

    concat_expr = "".join(concat_nodes) + f"concat=n={num_imgs}:v=1:a=0[vraw];"

    badge_text = cfg["badge"].replace(":", "\\:").replace("'", "")
    hook_title = cfg["hook_title"].replace(":", "\\:").replace("'", "")
    hook_sub = cfg["hook_sub"].replace(":", "\\:").replace("'", "")

    # Overlays
    overlay_filters = (
        f"[vraw]"
        f"drawbox=y=0:w=1080:h=320:color=black@0.5:t=fill,"
        f"drawbox=x=70:y=120:w=940:h=68:color=darkred@0.95:t=fill,"
        f"drawbox=x=70:y=120:w=940:h=68:color=gold@0.9:t=3,"
        f"drawtext=fontfile=/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf:text='{badge_text}':fontcolor=white:fontsize=32:x=(w-text_w)/2:y=138,"
        f"drawbox=enable='lte(t,4.5)':x=60:y=450:w=960:h=220:color=black@0.88:t=fill,"
        f"drawbox=enable='lte(t,4.5)':x=60:y=450:w=960:h=220:color=darkred@0.9:t=4,"
        f"drawtext=enable='lte(t,4.5)':fontfile=/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf:text='{hook_title}':fontcolor=gold:fontsize=40:x=(w-text_w)/2:y=490,"
        f"drawtext=enable='lte(t,4.5)':fontfile=/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf:text='{hook_sub}':fontcolor=white:fontsize=26:x=(w-text_w)/2:y=570,"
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
    print(f"📲 Delivered directly to PhoneShare: {cfg['phone_output']} ({cfg['phone_output'].stat().st_size // (1024*1024)} MB)")

def main():
    generate_voiceovers()
    convert_vtt_to_ass()
    for vid_key, cfg in SCRIPTS.items():
        if cfg["phone_output"].exists() and cfg["phone_output"].stat().st_size > 1000000:
            print(f"✅ {vid_key} already exists in PhoneShare ({cfg['phone_output'].stat().st_size // 1024} KB), skipping render.")
            continue
        render_video(vid_key, cfg)
    print("\n🎉 ALL 3 ENTERTAINMENT TEA BATCH 2 VIDEOS RENDERED & DELIVERED TO PHONESHARE!")

if __name__ == "__main__":
    main()
