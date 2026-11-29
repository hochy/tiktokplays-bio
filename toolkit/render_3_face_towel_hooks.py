#!/usr/bin/env python3
import os
import subprocess
from pathlib import Path

WORKSPACE = Path("/home/jeremy/Documents/antigravity/keen-rutherford")
ASSETS_DIR = WORKSPACE / "assets/face_towel"
PHONESHARE_DIR = Path("/home/jeremy/PhoneShare")

V1_PATH = ASSETS_DIR / "20261117_072810.mp4"
V2_PATH = ASSETS_DIR / "20261117_073132.mp4"

TEMP_DIR = Path("/tmp/face_towel_multihook")
TEMP_DIR.mkdir(parents=True, exist_ok=True)

def sec_to_ass(s):
    h = int(s // 3600)
    m = int((s % 3600) // 60)
    sec = s % 60
    return f"{h}:{m:02d}:{sec:05.2f}"

def render_hook_video(name, scenes, cues, voiceover_file, out_file):
    print(f"\n==================================================")
    print(f"🎬 RENDERING: {name}")
    print(f"==================================================")

    # 1. Generate ASS subtitle file
    ass_path = TEMP_DIR / f"{name}_subtitles.ass"
    lines = [
        "[Script Info]",
        f"Title: {name} Subtitles",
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

    for s_time, e_time, text in cues:
        style = "HookYellow" if any(k in text.lower() for k in ["breakout", "towel", "ruin", "spend", "$20", "flash sale", "orange cart", "scam"]) else "BodyWhite"
        lines.append(f"Dialogue: 0,{sec_to_ass(s_time)},{sec_to_ass(e_time)},{style},,0,0,0,,{text.upper()}")

    ass_path.write_text("\n".join(lines), encoding="utf-8")

    # 2. Render each cut segment
    seg_files = []
    for i, (src, start, dur, label) in enumerate(scenes):
        seg_out = TEMP_DIR / f"{name}_seg_{i:02d}.mp4"
        seg_files.append(seg_out)
        print(f"[{i+1}/{len(scenes)}] Cutting {label} ({dur:.2f}s from {start}s)...")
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
            str(seg_out)
        ]
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, check=True)

    # 3. Concat segments
    concat_list = TEMP_DIR / f"{name}_concat.txt"
    with open(concat_list, "w") as f:
        for seg in seg_files:
            f.write(f"file '{seg}'\n")

    combined_video = TEMP_DIR / f"{name}_combined.mp4"
    cmd_concat = ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list), "-c", "copy", str(combined_video)]
    subprocess.run(cmd_concat, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, check=True)

    # 4. Composite final with subtitles, voiceover, and universal 8-bit yuv420p format
    print(f"Compositing final universal MP4 with subtitles...")
    cmd_final = [
        "ffmpeg", "-y",
        "-i", str(combined_video),
        "-i", str(voiceover_file),
        "-vf", f"ass={ass_path},format=yuv420p",
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "19",
        "-profile:v", "high",
        "-level", "4.1",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac",
        "-b:a", "192k",
        "-ar", "44100",
        "-ac", "2",
        "-movflags", "+faststart",
        "-shortest",
        str(out_file)
    ]
    subprocess.run(cmd_final, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, check=True)
    print(f"🎉 Rendered: {out_file}")

def main():
    # HOOK 2: The Hygiene Shock / Breakouts Reality Check (61.4s)
    scenes_h2 = [
        # Scene 1: Macro damp towel squeezing (0.00s - 11.59s)
        (V1_PATH, 16.0, 11.59, "Damp Towel Close-Up Hook"),
        # Scene 2: Faucet & hand hesitation (11.59s - 18.47s)
        (V1_PATH, 1.5, 6.88, "Faucet & Hesitation"),
        # Scene 3: Pack hanging on wall (18.47s - 27.78s)
        (V1_PATH, 47.0, 9.31, "Wall Mounted Pack"),
        # Scene 4: Bottom pull ASMR (27.78s - 34.00s)
        (V1_PATH, 53.5, 6.22, "Pull Dispenser"),
        # Scene 5: Texture close-up (34.00s - 44.57s)
        (V1_PATH, 64.0, 10.57, "Pearl & Velvet Texture"),
        # Scene 6: Sink & faucet wipe (44.57s - 54.00s)
        (V1_PATH, 112.0, 9.43, "Sink Wipe Test"),
        # Scene 7: Hero pack & CTA (54.00s - 61.42s)
        (V2_PATH, 2.0, 7.42, "Hero Pack CTA")
    ]
    cues_h2 = [
        (0.10, 5.90, "If you're dealing with stubborn breakouts or ruined skin..."),
        (5.85, 11.59, "Damp bath towels trap bacteria, dead skin, and mildew 🦠"),
        (11.59, 18.47, "You're literally wiping yesterday's bacteria back into your pores!"),
        (18.47, 22.50, "That is why everyone is switching to USTEL towels ✨"),
        (22.50, 27.78, "Unlike bulky cardboard boxes, these hang right on your wall!"),
        (27.78, 31.32, "You get a massive 168 sheets in one pack."),
        (31.32, 36.52, "One side is pearl-textured to pull away makeup and dirt."),
        (36.52, 40.06, "The flip side is baby-soft velvet for pat drying."),
        (40.06, 44.57, "Zero lint, fragrance-free, and never tears when soaked."),
        (44.57, 49.76, "After drying, use it to wipe down your sink and faucet spotless!"),
        (49.76, 58.68, "Name brands charge $20 for 50 wipes. This 168-pack is under $10!"),
        (58.68, 61.42, "Grab yours in the orange cart below before deal ends ⬇️")
    ]
    if not (ASSETS_DIR / "face_towel_hook2_hygiene.mp4").exists():
        render_hook_video(
            "hook2_hygiene",
            scenes_h2,
            cues_h2,
            ASSETS_DIR / "voiceover_hook2_hygiene.mp3",
            ASSETS_DIR / "face_towel_hook2_hygiene.mp4"
        )
    else:
        print("Hook 2 already rendered, skipping...")

    # HOOK 3: The Price Anchor / Value Callout (61.1s - >60s for Creator Rewards)
    scenes_h3 = [
        # Scene 1: Hero shot holding 168-pack (0.00s - 7.50s)
        (V2_PATH, 0.5, 7.50, "Hero Pack Value Hook"),
        # Scene 2: Flimsy comparison / Old towel (7.50s - 13.91s)
        (V1_PATH, 16.0, 6.41, "Old Box/Towel Comparison"),
        # Scene 3: Hanging pack on wall (13.91s - 20.74s)
        (V1_PATH, 46.5, 6.83, "Hanging on Wall"),
        # Scene 4: Bottom pull ASMR (20.74s - 26.00s)
        (V1_PATH, 53.5, 5.26, "Bottom Pull ASMR"),
        # Scene 5: Dual texture macro & flip (26.00s - 40.10s)
        (V1_PATH, 63.5, 14.10, "Pearl & Velvet Texture"),
        # Scene 6: Sink and faucet wipe (40.10s - 51.10s)
        (V1_PATH, 112.0, 11.00, "Sink Wipe Test"),
        # Scene 7: Final CTA holding pack (51.10s - 61.10s)
        (V2_PATH, 2.0, 10.00, "Orange Cart CTA")
    ]
    cues_h3 = [
        (0.10, 7.50, "Do NOT spend $20 on name-brand face towels 💸"),
        (7.50, 13.91, "Most brands give you 50 wipes in a flimsy soaked box."),
        (13.91, 20.74, "These USTEL towels hang on your wall hook—you get 168 sheets!"),
        (20.74, 22.73, "Look at how thick this fabric is."),
        (22.73, 28.00, "600g cotton: Pearl-weave side grabs dirt, oil, and makeup."),
        (28.00, 33.47, "Velvet-soft side is made for sensitive skin."),
        (33.47, 40.10, "Literally won't rip when wet and leaves zero fuzz behind!"),
        (40.10, 47.11, "Don't toss it—use it to wipe down your sink and faucet clean 🧼"),
        (47.11, 51.10, "Clean Skin Club charges $18 for only 50 wipes."),
        (51.10, 56.61, "This giant 168-pack is on flash sale right now under $10!"),
        (56.61, 60.89, "Tap the orange shopping cart right down here ⬇️")
    ]
    render_hook_video(
        "hook3_price",
        scenes_h3,
        cues_h3,
        ASSETS_DIR / "voiceover_hook3_price.mp3",
        ASSETS_DIR / "face_towel_hook3_price.mp4"
    )

    # Rename Hook 1 cleanly
    h1_src = ASSETS_DIR / "face_towel_viral_final.mp4"
    h1_dest = ASSETS_DIR / "face_towel_hook1_esthetician.mp4"
    if h1_src.exists():
        subprocess.run(["cp", str(h1_src), str(h1_dest)], check=True)

    # Copy all 3 into PhoneShare
    print("\nCopying all 3 viral hooks to PhoneShare...")
    subprocess.run(["cp", str(h1_dest), str(PHONESHARE_DIR / "face_towel_hook1_esthetician.mp4")], check=True)
    subprocess.run(["cp", str(ASSETS_DIR / "face_towel_hook2_hygiene.mp4"), str(PHONESHARE_DIR / "face_towel_hook2_hygiene.mp4")], check=True)
    subprocess.run(["cp", str(ASSETS_DIR / "face_towel_hook3_price.mp4"), str(PHONESHARE_DIR / "face_towel_hook3_price.mp4")], check=True)

    print("\n==================================================")
    print("🎉 ALL 3 VIRAL HOOKS RENDERED & COPIED TO PHONESHARE!")
    print("==================================================")

if __name__ == "__main__":
    main()
