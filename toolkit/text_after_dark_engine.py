#!/usr/bin/env python3
"""
Texts After Dark - Engine for FourLights
Generates two high-performing formats from dramatic text story threads:
1. Format A (Native Photo Mode Carousel): High-res 1080x1920 PNG slides (iOS dark-mode iMessage UI, cliffhanger splits)
2. Format B (Creator Rewards Video): >60s/120s MP4 video with natural dual-voice edge-tts narration, subtle ambient score, and dynamic slide pacing
"""

import os
import sys
import json
import asyncio
import subprocess
import re
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

ROOT_DIR = Path(__file__).resolve().parent.parent
VENV_BIN = ROOT_DIR / "toolkit" / "venv" / "bin"
EDGE_TTS_BIN = str(VENV_BIN / "edge-tts")
BATCH_RENDER_SCRIPT = ROOT_DIR / "toolkit" / "render_frames_batch.js"
NODE_MODULES = ROOT_DIR / "node_modules"

SAMPLE_STORY = {
    "id": "texts_01_the_airbnb_suite_hijack",
    "title": "The Airbnb Master Suite Takeover",
    "contact": {
        "name": "Courtney (Sister-in-Law)",
        "initials": "C",
        "avatar_bg": "#5856D6",
        "voice": "en-US-EmmaNeural"
    },
    "protagonist": {
        "name": "Sarah",
        "voice": "en-US-AriaNeural"
    },
    "timestamp_header": "Thursday 3:42 PM",
    "slides": [
        {
            "slide_num": 1,
            "messages": [
                {"sender": "them", "text": "Hey! Just wanted to give you and Mark a heads up before your flight lands in Scottsdale."},
                {"sender": "me", "text": "Landing in 30 mins! Has everyone checked into the Airbnb yet?"},
                {"sender": "them", "text": "Yeah we got here around noon! The place is stunning. We actually rearranged the room assignments a little."},
                {"sender": "me", "text": "What do you mean rearranged? Mark and I specifically paid $1,400 for the king master suite with the private balcony."},
                {"sender": "them", "text": "I know, but Brad and I have two toddlers and they really need the extra floor space for their pack-and-plays. We put you guys in the twin room downstairs!"},
                {"sender": "me", "text": "Courtney, that room has twin bunk beds and shares a hallway bathroom with five college kids."}
            ]
        },
        {
            "slide_num": 2,
            "messages": [
                {"sender": "them", "text": "It's really not a big deal Sarah, you guys don't have kids so you're barely going to be in the room anyway."},
                {"sender": "me", "text": "We paid $1,400. The twin room was listed for $450. Are you refunding us the $950 difference right now?"},
                {"sender": "them", "text": "Well no... we all agreed to split the total house cost as a family. Family helps family on vacation."},
                {"sender": "me", "text": "We didn't split evenly. We literally sent our portion based on the master bedroom tier Brad put in the spreadsheet."},
                {"sender": "them", "text": "Brad didn't realize how much luggage toddlers have. You're being really selfish over a bedroom."}
            ]
        },
        {
            "slide_num": 3,
            "messages": [
                {"sender": "me", "text": "Selfish? You took our prepaid suite without asking us, and expect us to subsidize your luxury vacation."},
                {"sender": "them", "text": "If you're going to bring negative energy to my birthday trip, maybe you should just go stay at a hotel."},
                {"sender": "me", "text": "Courtney, whose credit card is the Airbnb reservation actually booked on?"},
                {"sender": "them", "text": "Brad booked it."},
                {"sender": "me", "text": "No. Brad asked Mark to book it on his Amex Platinum for the travel insurance points. Mark is the primary registered guest on the entire house reservation."},
                {"sender": "them", "text": "...what are you saying?"}
            ]
        },
        {
            "slide_num": 4,
            "messages": [
                {"sender": "me", "text": "I'm saying Mark just called the host from the tarmac. The host is re-coding the master bedroom digital door lock right now."},
                {"sender": "me", "text": "Your luggage has 20 minutes to be moved down to the twin room, or the host is sending the property manager to set it on the patio."},
                {"sender": "them", "text": "YOU WOULD NOT DARE KICK MY CHILDREN OUT OF THE MASTER BEDROOM."},
                {"sender": "me", "text": "Your children can sleep comfortably on the bunk beds you assigned to us. We will be at the house in 15 minutes. Have our keys on the kitchen island."}
            ]
        },
        {
            "slide_num": 5,
            "messages": [
                {"sender": "them", "text": "My mom is crying. You ruined the entire trip before you even walked through the front door."},
                {"sender": "me", "text": "Door code worked perfectly. Master balcony view is gorgeous. Let us know if you need extra towels for the bunk room :)"}
            ]
        }
    ],
    "tiktok_caption": "When your sister-in-law steals your prepaid $1,400 master suite at the family Airbnb... 💀 Drop a follow for daily drama 💀 #textstory #texts #storytime #familydrama #inlaws #relatable"
}

HTML_SLIDE_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<style>
  * {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "SF Pro Display", "Helvetica Neue", Arial, sans-serif;
  }
  body {
    width: 1080px;
    height: 1920px;
    background-color: #000000;
    color: #FFFFFF;
    position: relative;
    overflow: hidden;
    padding: 130px 48px 240px 48px;
    display: flex;
    flex-direction: column;
  }

  /* Top Contact Bar */
  .contact-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding-bottom: 24px;
    border-bottom: 1px solid #1C1C1E;
    margin-bottom: 28px;
  }
  .back-btn {
    display: flex;
    align-items: center;
    color: #007AFF;
    font-size: 38px;
    font-weight: 500;
    cursor: pointer;
    gap: 8px;
  }
  .back-btn svg {
    width: 32px;
    height: 32px;
    fill: #007AFF;
  }
  .contact-profile {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
  }
  .contact-avatar {
    width: 80px;
    height: 80px;
    border-radius: 50%;
    background: __AVATAR_BG__;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 36px;
    font-weight: 700;
    color: #FFFFFF;
    margin-bottom: 8px;
    box-shadow: 0 4px 14px rgba(0,0,0,0.4);
  }
  .contact-name {
    font-size: 26px;
    font-weight: 600;
    color: #FFFFFF;
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .contact-name span {
    color: #8E8E93;
    font-size: 22px;
  }
  .facetime-btn svg {
    width: 44px;
    height: 44px;
    fill: #007AFF;
  }

  /* Timestamp Pill */
  .timestamp-row {
    text-align: center;
    margin-bottom: 34px;
  }
  .timestamp-text {
    font-size: 23px;
    font-weight: 500;
    color: #8E8E93;
    letter-spacing: 0.3px;
  }

  /* Messages Thread */
  .messages-container {
    flex-grow: 1;
    display: flex;
    flex-direction: column;
    gap: 16px;
    max-width: 984px;
    margin: 0 auto;
    width: 100%;
  }

  .message-row {
    display: flex;
    width: 100%;
  }
  .message-row.them {
    justify-content: flex-start;
  }
  .message-row.me {
    justify-content: flex-end;
  }

  .bubble {
    max-width: 740px;
    padding: 20px 28px;
    border-radius: 32px;
    font-size: 34px;
    line-height: 1.38;
    word-wrap: break-word;
    letter-spacing: -0.2px;
  }
  .message-row.them .bubble {
    background-color: #262628;
    color: #FFFFFF;
    border-bottom-left-radius: 8px;
  }
  .message-row.me .bubble {
    background-color: #007AFF;
    color: #FFFFFF;
    border-bottom-right-radius: 8px;
  }

  /* Delivered Status */
  .status-row {
    text-align: right;
    margin-top: -6px;
    margin-bottom: 8px;
  }
  .status-text {
    font-size: 20px;
    font-weight: 500;
    color: #8E8E93;
    padding-right: 12px;
  }

  /* Slide Counter / Swipe CTA Badge */
  .bottom-nav {
    display: flex;
    justify-content: center;
    align-items: center;
    margin-top: auto;
    padding-top: 20px;
  }
  .swipe-pill {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.18);
    color: #FFFFFF;
    font-size: 22px;
    font-weight: 600;
    padding: 10px 24px;
    border-radius: 24px;
    display: flex;
    align-items: center;
    gap: 10px;
    letter-spacing: 0.5px;
  }
  .swipe-pill svg {
    width: 20px;
    height: 20px;
    fill: #007AFF;
  }

  /* Follow CTA Card (Slide 5 High-Conversion Hook) */
  .follow-cta-card {
    background: linear-gradient(135deg, rgba(28, 28, 30, 0.96), rgba(38, 38, 42, 0.96));
    border: 2px solid #007AFF;
    box-shadow: 0 16px 40px rgba(0, 122, 255, 0.3);
    border-radius: 28px;
    padding: 34px 28px;
    margin-top: 32px;
    text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 14px;
    animation: pulse 2s infinite ease-in-out;
  }
  .cta-badge-pill {
    background: #007AFF;
    color: #FFFFFF;
    font-size: 20px;
    font-weight: 800;
    padding: 6px 18px;
    border-radius: 20px;
    letter-spacing: 1px;
    text-transform: uppercase;
    display: inline-flex;
    align-items: center;
    gap: 6px;
  }
  .cta-headline {
    font-size: 34px;
    font-weight: 700;
    color: #FFFFFF;
    line-height: 1.25;
    letter-spacing: -0.3px;
  }
  .cta-subtext {
    font-size: 23px;
    font-weight: 500;
    color: #A1A1A6;
    line-height: 1.35;
  }
  .cta-action-btn {
    background: #FFFFFF;
    color: #000000;
    font-size: 23px;
    font-weight: 700;
    padding: 14px 34px;
    border-radius: 32px;
    display: inline-flex;
    align-items: center;
    gap: 10px;
    margin-top: 6px;
    box-shadow: 0 6px 20px rgba(255, 255, 255, 0.2);
  }
  .cta-action-btn svg {
    width: 24px;
    height: 24px;
    fill: #000000;
  }
</style>
</head>
<body>

  <!-- Top Header -->
  <div class="contact-header">
    <div class="back-btn">
      <svg viewBox="0 0 24 24"><path d="M15.41 7.41L14 6l-6 6 6 6 1.41-1.41L10.83 12z"/></svg>
    </div>
    <div class="contact-profile">
      <div class="contact-avatar">__AVATAR_INITIALS__</div>
      <div class="contact-name">__CONTACT_NAME__ <span>›</span></div>
    </div>
    <div class="facetime-btn">
      <svg viewBox="0 0 24 24"><path d="M17 10.5V7c0-.55-.45-1-1-1H4c-.55 0-1 .45-1 1v10c0 .55.45 1 1 1h12c.55 0 1-.45 1-1v-3.5l4 4v-11l-4 4z"/></svg>
    </div>
  </div>

  <!-- Timestamp -->
  <div class="timestamp-row">
    <span class="timestamp-text">__TIMESTAMP_HEADER__</span>
  </div>

  <!-- Messages Container -->
  <div class="messages-container">
    __MESSAGES_HTML__
  </div>

  <!-- Bottom Swipe CTA -->
  <div class="bottom-nav">
    __BOTTOM_CTA_HTML__
  </div>

</body>
</html>
"""


def render_batch_frames(tasks: list):
    """Renders multiple HTML strings to PNGs in a single headless browser session."""
    if not tasks:
        return
    tmp_json = f"/tmp/render_tasks_{os.getpid()}_{abs(hash(str(tasks[0]))) % 100000}.json"
    with open(tmp_json, "w", encoding="utf-8") as f:
        json.dump(tasks, f)
    env = os.environ.copy()
    env["NODE_PATH"] = str(NODE_MODULES)
    cmd = ["node", str(BATCH_RENDER_SCRIPT), tmp_json]
    subprocess.run(cmd, env=env, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if os.path.exists(tmp_json):
        os.remove(tmp_json)


def render_html_to_png(html_str: str, out_png: str):
    """Renders a single 1080x1920 PNG from HTML string."""
    render_batch_frames([{"html": html_str, "out_png": str(out_png)}])


def build_slide_html(story: dict, slide_idx: int, up_to_msg_idx: int = None, show_cta_card: bool = False, for_video: bool = False) -> str:
    """Builds HTML for a slide, optionally showing only messages up to up_to_msg_idx for dynamic reveals."""
    slide = story["slides"][slide_idx]
    contact = story["contact"]
    avatar_bg = contact.get("avatar_bg", "#5856D6")
    avatar_initials = contact.get("initials", contact["name"][0])
    contact_name = contact["name"]
    ts_header = story.get("timestamp_header", "Today 3:42 PM")
    total_slides = len(story["slides"])
    is_last_slide = (slide_idx == total_slides - 1)

    all_messages = slide["messages"]
    if up_to_msg_idx is None:
        messages = all_messages
    else:
        messages = all_messages[:up_to_msg_idx + 1]

    msgs_html = []
    for idx, m in enumerate(messages):
        sender = m["sender"]
        text = m["text"]
        msgs_html.append(f'<div class="message-row {sender}"><div class="bubble">{text}</div></div>')
        if sender == "me" and idx == len(messages) - 1:
            msgs_html.append('<div class="status-row"><span class="status-text">Delivered</span></div>')

    if for_video:
        # In video mode, NEVER show "SWIPE FOR NEXT PART" pill
        if is_last_slide and (show_cta_card or up_to_msg_idx is None or up_to_msg_idx == len(all_messages) - 1):
            cta_data = story.get("cta", {})
            badge_text = cta_data.get("badge", "DAILY TEXTS DRAMA")
            headline_text = cta_data.get("headline", "New Wild Story Tomorrow at 5:00 PM CST!")
            subtext_text = cta_data.get("subtext", "Follow @fourlights_main so you never miss a drop 💀")
            btn_text = cta_data.get("btn_text", "FOLLOW FOR DAILY DRAMA")

            follow_card = f'''<div class="follow-cta-card">
  <div class="cta-badge-pill">
    <svg viewBox="0 0 24 24" style="width:18px;height:18px;fill:#FFFFFF;"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z"/></svg>
    <span>{badge_text}</span>
  </div>
  <div class="cta-headline">{headline_text}</div>
  <div class="cta-subtext">{subtext_text}</div>
  <div class="cta-action-btn">
    <svg viewBox="0 0 24 24"><path d="M19 13h-6v6h-2v-6H5v-2h6V5h2v6h6v2z"/></svg>
    <span>{btn_text}</span>
  </div>
</div>'''
            msgs_html.append(follow_card)
        cta_html = ""
    else:
        # Photo Mode Carousel has swipe pills
        if is_last_slide and (show_cta_card or up_to_msg_idx is None or up_to_msg_idx == len(all_messages) - 1):
            cta_data = story.get("cta", {})
            badge_text = cta_data.get("badge", "DAILY TEXTS DRAMA")
            headline_text = cta_data.get("headline", "New Wild Story Tomorrow at 5:00 PM CST!")
            subtext_text = cta_data.get("subtext", "Follow @fourlights_main so you never miss a drop 💀")
            btn_text = cta_data.get("btn_text", "FOLLOW FOR DAILY DRAMA")

            follow_card = f'''<div class="follow-cta-card">
  <div class="cta-badge-pill">
    <svg viewBox="0 0 24 24" style="width:18px;height:18px;fill:#FFFFFF;"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z"/></svg>
    <span>{badge_text}</span>
  </div>
  <div class="cta-headline">{headline_text}</div>
  <div class="cta-subtext">{subtext_text}</div>
  <div class="cta-action-btn">
    <svg viewBox="0 0 24 24"><path d="M19 13h-6v6h-2v-6H5v-2h6V5h2v6h6v2z"/></svg>
    <span>{btn_text}</span>
  </div>
</div>'''
            msgs_html.append(follow_card)

            cta_html = '''<div class="swipe-pill" style="border-color: rgba(0, 122, 255, 0.4); background: rgba(0, 122, 255, 0.12);">
  <span>TAP + TO FOLLOW @FOURLIGHTS_MAIN</span>
  <svg viewBox="0 0 24 24" style="fill:#007AFF;"><path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z"/></svg>
</div>'''
        else:
            cta_html = '''<div class="swipe-pill">
  <span>SWIPE FOR NEXT PART</span>
  <svg viewBox="0 0 24 24"><path d="M8.59 16.59L13.17 12 8.59 7.41 10 6l6 6-6 6-1.41-1.41z"/></svg>
</div>'''

    html = HTML_SLIDE_TEMPLATE
    html = html.replace("__AVATAR_BG__", avatar_bg)
    html = html.replace("__AVATAR_INITIALS__", avatar_initials)
    html = html.replace("__CONTACT_NAME__", contact_name)
    html = html.replace("__TIMESTAMP_HEADER__", ts_header)
    html = html.replace("__MESSAGES_HTML__", "\n    ".join(msgs_html))
    html = html.replace("__BOTTOM_CTA_HTML__", cta_html)
    return html


def render_carousel_slides(story: dict, out_dir: Path) -> list:
    """Renders all slides for a story as 1080x1920 PNGs."""
    out_dir.mkdir(parents=True, exist_ok=True)
    slide_paths = []
    tasks = []

    for s_idx, slide in enumerate(story["slides"]):
        s_num = slide["slide_num"]
        out_png = out_dir / f"slide_{s_num:02d}.png"
        html = build_slide_html(story, s_idx)
        tasks.append({"html": html, "out_png": str(out_png)})
        slide_paths.append(str(out_png))

    render_batch_frames(tasks)
    for p in slide_paths:
        print(f"  ✅ Rendered Carousel Slide: {p}")

    return slide_paths


async def generate_speech_async(text: str, voice: str, out_file: str, rate: str = "+50%"):
    """Generates speech via edge-tts with punctuation cleanup and voice fallback."""
    clean_text = text.replace("’", "'").replace("“", '"').replace("”", '"').replace("—", "-")
    clean_text = re.sub(r'\?+', '?', clean_text)
    clean_text = re.sub(r'!+', '!', clean_text)
    
    voices_to_try = [voice]
    if "Andrew" in voice or "Brian" in voice:
        voices_to_try.append("en-US-GuyNeural")
    elif "Jenny" in voice:
        voices_to_try.append("en-US-EmmaNeural")
    else:
        voices_to_try.append("en-US-GuyNeural")

    for v in voices_to_try:
        cmd = [EDGE_TTS_BIN, "--voice", v, f"--rate={rate}", "--text", clean_text, "--write-media", out_file]
        for attempt in range(3):
            proc = await asyncio.create_subprocess_exec(*cmd, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE)
            _, err = await proc.communicate()
            if proc.returncode == 0 and os.path.exists(out_file) and os.path.getsize(out_file) > 100:
                return
            await asyncio.sleep(0.5)

    raise RuntimeError(f"edge-tts failed for text: {clean_text[:30]}")


def get_audio_duration(file_path: str) -> float:
    """Returns duration in seconds using ffprobe."""
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        file_path
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return float(res.stdout.strip())


def compile_story_video(story: dict, out_dir: Path, out_mp4: str, rate: str = "+50%") -> str:
    """
    Compiles full Creator Rewards video with dynamic message reveals:
    1. Generates dialogue audio for each message with character voices at 1.5x speed.
    2. Builds progressive frames where text bubbles appear sequentially as spoken (no swipe pill).
    3. Encodes video segments for each message and concatenates into master video.
    """
    audio_dir = out_dir / "audio_clips_fast"
    audio_dir.mkdir(parents=True, exist_ok=True)
    frames_dir = out_dir / "dynamic_frames"
    frames_dir.mkdir(parents=True, exist_ok=True)

    contact_voice = story["contact"].get("voice", "en-US-JennyNeural")
    me_voice = story["protagonist"].get("voice", "en-US-GuyNeural")

    print("\n🎙️ Generating voiceover dialogue with edge-tts (50% faster)...")
    # Step 1: Generate audio clips
    for slide_idx, slide in enumerate(story["slides"]):
        for msg_idx, m in enumerate(slide["messages"]):
            voice = contact_voice if m["sender"] == "them" else me_voice
            out_clip = str(audio_dir / f"clip_s{slide_idx+1}_m{msg_idx+1}.mp3")
            if not os.path.exists(out_clip) or os.path.getsize(out_clip) < 100:
                asyncio.run(generate_speech_async(m["text"], voice, out_clip, rate=rate))

    # Step 2: Build progressive frames tasks & segment specs
    total_slides = len(story["slides"])
    step_tasks = []
    frame_render_tasks = []

    global_step = 0
    for slide_idx, slide in enumerate(story["slides"]):
        num_msgs = len(slide["messages"])
        is_last_slide = (slide_idx == total_slides - 1)

        for msg_idx in range(num_msgs):
            global_step += 1
            is_last_in_slide = (msg_idx == num_msgs - 1)
            is_last_in_story = (is_last_slide and is_last_in_slide)

            frame_png = str(frames_dir / f"frame_s{slide_idx+1}_m{msg_idx+1}.png")
            html = build_slide_html(story, slide_idx, up_to_msg_idx=msg_idx, show_cta_card=is_last_in_story, for_video=True)
            frame_render_tasks.append({"html": html, "out_png": frame_png})

            clip_file = str(audio_dir / f"clip_s{slide_idx+1}_m{msg_idx+1}.mp3")
            clip_dur = get_audio_duration(clip_file)

            if is_last_in_story:
                pause = 1.8
            elif is_last_in_slide:
                pause = 0.65
            else:
                pause = 0.18

            step_dur = clip_dur + pause
            seg_mp4 = str(out_dir / f"seg_step_{global_step:03d}.mp4")

            step_tasks.append({
                "step_num": global_step,
                "frame_png": frame_png,
                "clip_file": clip_file,
                "pause": pause,
                "dur": step_dur,
                "seg_mp4": seg_mp4
            })

    # Step 3: Batch render progressive frames
    print(f"\n🖼️ Batch rendering {len(frame_render_tasks)} progressive frames (texts appearing sequentially)...")
    render_batch_frames(frame_render_tasks)
    print(f"✨ All {len(frame_render_tasks)} frames rendered!")

    # Step 4: Parallel render video segments
    def render_segment(task):
        cmd = [
            "ffmpeg", "-y",
            "-loop", "1", "-t", f"{task['dur']:.3f}", "-i", task["frame_png"],
            "-i", task["clip_file"],
            "-af", f"apad=pad_dur={task['pause']:.3f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
            "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k",
            "-shortest",
            task["seg_mp4"]
        ]
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        return task["seg_mp4"]

    print(f"\n🎬 Encoding {len(step_tasks)} dynamic video segments...")
    with ThreadPoolExecutor(max_workers=4) as executor:
        segment_files = list(executor.map(render_segment, step_tasks))

    # Step 5: Concatenate all segments into master video
    concat_list_txt = out_dir / "concat_list.txt"
    with open(concat_list_txt, "w") as f:
        for seg in segment_files:
            f.write(f"file '{seg}'\n")

    print(f"\n🎬 Concatenating into master video: {out_mp4}...")
    cmd = [
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0", "-i", str(concat_list_txt),
        "-c", "copy",
        out_mp4
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

    final_dur = get_audio_duration(out_mp4)
    print(f"🎉 Successfully created dynamic Texts After Dark video! Duration: {final_dur:.1f}s")
    return out_mp4


def run_pipeline(story: dict = None, out_base_dir: str = "/home/jeremy/PhoneShare/texts_after_dark", fmt: str = "all"):
    """Runs generation for specified format ('all', 'carousel', or 'video')."""
    if story is None:
        story = SAMPLE_STORY

    out_dir = Path(out_base_dir) / story["id"]
    out_dir.mkdir(parents=True, exist_ok=True)

    print("===============================================================")
    print(f"🚀 TEXTS AFTER DARK ENGINE: {story['title']}")
    print(f"📁 Destination: {out_dir}")
    print("===============================================================")

    slide_pngs = []
    # 1. Render Format A: Native Photo Mode Carousel
    if fmt in ("all", "carousel"):
        print("\n[FORMAT A] Rendering Native Photo Mode Carousel (1080x1920 PNGs)...")
        slide_pngs = render_carousel_slides(story, out_dir / "photo_carousel")
        print(f"✨ Format A complete! {len(slide_pngs)} slides saved to {out_dir / 'photo_carousel'}")

    # 2. Render Format B: Creator Rewards Video
    out_mp4 = None
    if fmt in ("all", "video"):
        print("\n[FORMAT B] Rendering Creator Rewards >60s Video (1080x1920 MP4 with dynamic text reveal)...")
        out_mp4 = str(out_dir / f"{story['id']}.mp4")
        compile_story_video(story, out_dir, out_mp4)
        print(f"✨ Format B complete! Video saved to {out_mp4}")

    return {
        "story_id": story["id"],
        "slides": slide_pngs,
        "video": out_mp4
    }


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Texts After Dark Generation Engine")
    parser.add_argument("--batch", type=str, help="Path to batch JSON file containing multiple stories")
    parser.add_argument("--story-id", type=str, help="Specific story ID to generate from batch")
    parser.add_argument("--format", type=str, choices=["all", "carousel", "video"], default="all", help="Format to generate")
    parser.add_argument("--out", type=str, default="/home/jeremy/PhoneShare/texts_after_dark", help="Output directory")
    args = parser.parse_args()

    if args.batch:
        with open(args.batch, "r") as f:
            stories = json.load(f)
        if args.story_id:
            stories = [s for s in stories if s["id"] == args.story_id]
        print(f"📚 Loaded {len(stories)} stories from {args.batch}")
        for s in stories:
            run_pipeline(s, out_base_dir=args.out, fmt=args.format)
    else:
        run_pipeline(out_base_dir=args.out, fmt=args.format)


if __name__ == "__main__":
    main()
