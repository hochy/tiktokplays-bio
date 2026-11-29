#!/usr/bin/env python3
"""
Text-to-Song Video Engine (@ninajammin Style) with Whisper Word-Timestamp Sync
- Renders pixel-perfect 1080x1920 vertical frames (blank intro card + 6 progressive iOS iMessage bubbles)
- Uses faster-whisper word-level timestamps to:
  1. Auto-trim slow instrumental intros (>2.0s before first vocal) so vocals start at ~1.5s
  2. Pop each iMessage bubble onto screen at the exact timestamp the singer begins singing that text message
"""

import os
import re
import sys
import json
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from faster_whisper import WhisperModel

FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_REGULAR = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

TEST_DIR = Path("/home/jeremy/PhoneShare/text_song_test")

SAMPLE_THREAD = {
    "hook": "Texts from the coworker who invited us to her 'casual backyard BBQ' and sent this at 7 AM",
    "contact_name": " Brenda (HR)",
    "style_prompt": "2000s dramatic emo pop-punk duet, male and female vocals, catchy emotional chorus, electric guitars, 128 BPM, immediate vocals no intro",
    "messages": [
        {
            "sender": "them",
            "text": "Hey!! Hope you had fun at my backyard BBQ yesterday! Please Venmo me $18.42 by noon today :)",
            "anchors": ["hope", "fun", "backyard", "yesterday", "venmo"]
        },
        {
            "sender": "me",
            "text": "Wait $18.42 for what?? I brought a 12-pack of craft beer and a bowl of guacamole",
            "anchors": ["wait", "what", "brought", "craft", "beer", "guacamole"]
        },
        {
            "sender": "them",
            "text": "$6.50 for your Costco burger patty, $4.92 for one slice of birthday cake, and $7.00 for patio chair rental & ambient electricity",
            "anchors": ["six", "fifty", "costco", "burger", "patty", "slice", "birthday"]
        },
        {
            "sender": "me",
            "text": "Did you just bill me seven dollars for sitting in a plastic lawn chair in the sun??",
            "anchors": ["did", "bill", "sitting", "plastic", "lawn", "sun"]
        },
        {
            "sender": "them",
            "text": "My husband ran the Bluetooth speaker for 4 hours and electricity isn't free. Also if you didn't eat the cake frosting it's still $4.92.",
            "anchors": ["husband", "ran", "bluetooth", "speaker", "hours", "frosting"]
        },
        {
            "sender": "me",
            "text": "I'm deducting $25.00 for my guacamole and my appearance fee. You now owe me $6.58. Please pay by noon :)",
            "anchors": ["deducting", "twenty", "appearance", "fee", "owe", "fifty-eight", "smiley"]
        }
    ]
}

_whisper_model = None

def get_whisper():
    global _whisper_model
    if _whisper_model is None:
        print("🎙️ Loading faster-whisper (base.en, int8) for vocal alignment...")
        _whisper_model = WhisperModel("base.en", device="cpu", compute_type="int8")
    return _whisper_model


EMOJI_PATTERN = re.compile(r"[\U00010000-\U0010ffff]|[\u2600-\u27bf]", flags=re.UNICODE)


def clean_text_for_display(text: str) -> str:
    """Strips unsupported emoji symbols that would render as missing-glyph tofu boxes in standard fonts."""
    cleaned = EMOJI_PATTERN.sub("", text)
    return " ".join(cleaned.split())


def wrap_text(text, font, max_width, draw):
    words = clean_text_for_display(text).split()
    lines, cur = [], []
    for w in words:
        test = " ".join(cur + [w])
        bbox = draw.textbbox((0, 0), test, font=font)
        if (bbox[2] - bbox[0]) <= max_width:
            cur.append(w)
        else:
            if cur:
                lines.append(" ".join(cur))
            cur = [w]
    if cur:
        lines.append(" ".join(cur))
    return lines


def render_imessage_frame(hook_text, contact_name, messages_up_to, output_path, cover_badge_text=None):
    """Renders a 1080x1920 vertical frame matching @ninajammin's viral layout with optional TikTok cover badge."""
    W, H = 1080, 1920
    img = Image.new("RGB", (W, H), (0, 0, 0))
    draw = ImageDraw.Draw(img)

    font_hook = ImageFont.truetype(FONT_BOLD, 46)
    font_header = ImageFont.truetype(FONT_BOLD, 26)
    font_msg = ImageFont.truetype(FONT_REGULAR, 26)
    font_small = ImageFont.truetype(FONT_REGULAR, 20)
    font_badge = ImageFont.truetype(FONT_BOLD, 68)

    # 1. Top Hook (Safe Zone: starts at y=180, width=860)
    hook_lines = wrap_text(hook_text, font_hook, 860, draw)
    y_hook = 180
    for line in hook_lines:
        bbox = draw.textbbox((0, 0), line, font=font_hook)
        lw = bbox[2] - bbox[0]
        draw.text(((W - lw) // 2, y_hook), line, font=font_hook, fill=(255, 255, 255))
        y_hook += 58

    # 2. Main Card (Safe Zone: left 55px, right 185px margin for TikTok action buttons, bottom safe above caption)
    card_x = 55
    card_w = 840
    card_y = max(y_hook + 35, 430)
    card_h = 1000

    draw.rounded_rectangle([card_x, card_y, card_x + card_w, card_y + card_h], radius=32, fill=(255, 255, 255))
    draw.rounded_rectangle([card_x, card_y, card_x + card_w, card_y + 80], radius=32, fill=(245, 245, 247))
    draw.rectangle([card_x, card_y + 50, card_x + card_w, card_y + 80], fill=(245, 245, 247))
    draw.line([(card_x, card_y + 80), (card_x + card_w, card_y + 80)], fill=(220, 220, 225), width=2)

    draw.text((card_x + 25, card_y + 26), "<", font=font_header, fill=(0, 122, 255))
    nbbox = draw.textbbox((0, 0), contact_name.strip(), font=font_header)
    nw = nbbox[2] - nbbox[0]
    draw.text((card_x + (card_w - nw) // 2, card_y + 26), contact_name.strip(), font=font_header, fill=(20, 20, 20))

    ts = "iMessage • Today 7:04 AM"
    tbbox = draw.textbbox((0, 0), ts, font=font_small)
    tw = tbbox[2] - tbbox[0]
    draw.text((card_x + (card_w - tw) // 2, card_y + 98), ts, font=font_small, fill=(142, 142, 147))

    cur_y = card_y + 138
    max_bubble_text_w = 600
    line_h = 34
    pad_x, pad_y = 22, 14
    gap = 12

    for idx, m in enumerate(messages_up_to):
        is_me = (m["sender"] == "me")
        lines = wrap_text(m["text"], font_msg, max_bubble_text_w, draw)
        text_h = len(lines) * line_h

        widest = 0
        for l in lines:
            lb = draw.textbbox((0, 0), l, font=font_msg)
            widest = max(widest, lb[2] - lb[0])

        bubble_w = widest + pad_x * 2
        bubble_h = text_h + pad_y * 2

        if is_me:
            bx = card_x + card_w - 26 - bubble_w
            bg_color = (0, 122, 255)
            txt_color = (255, 255, 255)
        else:
            bx = card_x + 26
            bg_color = (233, 233, 235)
            txt_color = (15, 15, 15)

        draw.rounded_rectangle([bx, cur_y, bx + bubble_w, cur_y + bubble_h], radius=24, fill=bg_color)

        ty = cur_y + pad_y
        for l in lines:
            draw.text((bx + pad_x, ty), l, font=font_msg, fill=txt_color)
            ty += line_h

        cur_y += bubble_h + gap

        if is_me and idx == len(messages_up_to) - 1 and not cover_badge_text:
            deliv = "Delivered"
            db = draw.textbbox((0, 0), deliv, font=font_small)
            dw = db[2] - db[0]
            draw.text((card_x + card_w - 32 - dw, cur_y - 4), deliv, font=font_small, fill=(142, 142, 147))

    # Optional TikTok In-App Style Red Cover Badge with Black Brackets
    if cover_badge_text:
        b_lines = wrap_text(cover_badge_text.upper(), font_badge, 760, draw)
        line_height = 80
        b_text_h = len(b_lines) * line_height

        badge_w = 820
        badge_h = b_text_h + 50
        badge_x = (W - badge_w) // 2
        badge_y = 920 - (badge_h // 2)

        # Drop shadow
        draw.rounded_rectangle([badge_x + 6, badge_y + 6, badge_x + badge_w + 6, badge_y + badge_h + 6], radius=20, fill=(0, 0, 0))
        # TikTok Red #FE2C55
        draw.rounded_rectangle([badge_x, badge_y, badge_x + badge_w, badge_y + badge_h], radius=20, fill=(254, 44, 85))

        b_ty = badge_y + (badge_h - b_text_h) // 2
        for l in b_lines:
            bb = draw.textbbox((0, 0), l, font=font_badge)
            lw = bb[2] - bb[0]
            draw.text((badge_x + (badge_w - lw) // 2, b_ty), l, font=font_badge, fill=(255, 255, 255))
            b_ty += line_height

        # Black corner brackets (exact TikTok sticker template - heavy 10px)
        brk_len = 45
        brk_thick = 10
        brk_off = 10

        # TL ┌
        draw.line([(badge_x - brk_off, badge_y - brk_off), (badge_x - brk_off + brk_len, badge_y - brk_off)], fill=(0, 0, 0), width=brk_thick)
        draw.line([(badge_x - brk_off, badge_y - brk_off), (badge_x - brk_off, badge_y - brk_off + brk_len)], fill=(0, 0, 0), width=brk_thick)
        # TR ┐
        draw.line([(badge_x + badge_w + brk_off, badge_y - brk_off), (badge_x + badge_w + brk_off - brk_len, badge_y - brk_off)], fill=(0, 0, 0), width=brk_thick)
        draw.line([(badge_x + badge_w + brk_off, badge_y - brk_off), (badge_x + badge_w + brk_off, badge_y - brk_off + brk_len)], fill=(0, 0, 0), width=brk_thick)
        # BL └
        draw.line([(badge_x - brk_off, badge_y + badge_h + brk_off), (badge_x - brk_off + brk_len, badge_y + badge_h + brk_off)], fill=(0, 0, 0), width=brk_thick)
        draw.line([(badge_x - brk_off, badge_y + badge_h + brk_off), (badge_x - brk_off, badge_y + badge_h + brk_off - brk_len)], fill=(0, 0, 0), width=brk_thick)
        # BR ┘
        draw.line([(badge_x + badge_w + brk_off, badge_y + badge_h + brk_off), (badge_x + badge_w + brk_off - brk_len, badge_y + badge_h + brk_off)], fill=(0, 0, 0), width=brk_thick)
        draw.line([(badge_x + badge_w + brk_off, badge_y + badge_h + brk_off), (badge_x + badge_w + brk_off, badge_y + badge_h + brk_off - brk_len)], fill=(0, 0, 0), width=brk_thick)

    img.save(output_path)
    return output_path


def get_audio_duration(audio_path):
    res = subprocess.run([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(audio_path)
    ], capture_output=True, text=True, check=True)
    return float(res.stdout.strip())


def detect_message_timestamps(audio_path: Path, messages: list):
    """
    Runs faster-whisper transcription on the song and aligns each text message
    to the exact start timestamp of its corresponding vocal segment.
    """
    import numpy as np
    model = get_whisper()
    raw_pcm = subprocess.run([
        "ffmpeg", "-v", "error", "-i", str(audio_path),
        "-ar", "16000", "-ac", "1", "-f", "f32le", "-"
    ], capture_output=True, check=True).stdout
    audio_np = np.frombuffer(raw_pcm, dtype=np.float32)
    segments, _ = model.transcribe(audio_np, vad_filter=False)
    seg_list = list(segments)

    msg_starts = []
    curr_idx = 0

    for m_idx, msg in enumerate(messages):
        anchors = [a.lower() for a in msg.get("anchors", []) if len(a) >= 4]
        best_t = None
        for s_idx in range(curr_idx, len(seg_list)):
            stext = seg_list[s_idx].text.lower()
            if any(a in stext for a in anchors):
                best_t = seg_list[s_idx].start
                curr_idx = s_idx + 1
                break
        if best_t is not None:
            msg_starts.append(round(best_t, 2))
        else:
            prev = msg_starts[-1] if msg_starts else 0.0
            msg_starts.append(round(prev + 6.0, 2))

    # Enforce strictly increasing timestamps
    for i in range(1, len(msg_starts)):
        if msg_starts[i] <= msg_starts[i - 1] + 1.0:
            msg_starts[i] = round(msg_starts[i - 1] + 4.0, 2)

    # Calculate how much slow instrumental intro to trim so vocals kick in at ~1.2s
    first_vocal = msg_starts[0]
    trim_start = max(0.0, round(first_vocal - 1.2, 2)) if first_vocal > 2.2 else 0.0

    return msg_starts, trim_start


def build_song_video(audio_path: Path, output_mp4: Path, frame_paths: list, cover_frame_path: Path = None, messages: list = None):
    """
    Combines progressive iMessage frames with the generated song MP3 using exact Whisper vocal timestamps
    and auto-trims slow instrumental intros.
    Guarantees cover_frame is frame 0 for automatic TikTok grid thumbnail extraction.
    """
    raw_dur = get_audio_duration(audio_path)
    msgs = messages if messages is not None else SAMPLE_THREAD["messages"]
    msg_starts, trim_start = detect_message_timestamps(audio_path, msgs)

    print(f"🎯 [{output_mp4.name}] Detected vocal starts: {msg_starts} | Auto-trim intro: {trim_start:.2f}s")

    # Adjust timestamps relative to trimmed audio start
    adj_starts = [max(0.0, round(t - trim_start, 3)) for t in msg_starts]
    # Allow the final punchline and musical resolution chord to ring out naturally
    effective_dur = min(raw_dur - trim_start, max(72.0, adj_starts[-1] + 26.0))
    fade_start = max(0.0, effective_dur - 1.2)

    concat_txt = TEST_DIR / f"concat_{output_mp4.stem}.txt"
    lines = []

    # Cover frame (shows TikTok Red Badge + populated messages at t=0.0s for thumbnail extraction)
    if cover_frame_path:
        cover_dur = max(0.067, adj_starts[0]) if adj_starts[0] > 0.3 else 0.067
        lines.append(f"file '{cover_frame_path}'\n")
        lines.append(f"duration {cover_dur:.3f}\n")
        if adj_starts[0] <= 0.3:
            adj_starts[0] = 0.067
    else:
        adj_starts[0] = 0.0

    for i, fp in enumerate(frame_paths):
        start_t = adj_starts[i]
        end_t = adj_starts[i + 1] if (i + 1) < len(frame_paths) else effective_dur
        seg_dur = max(1.0, end_t - start_t)
        lines.append(f"file '{fp}'\n")
        lines.append(f"duration {seg_dur:.3f}\n")

    lines.append(f"file '{frame_paths[-1]}'\n")
    concat_txt.write_text("".join(lines), encoding="utf-8")

    cmd = [
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0", "-i", str(concat_txt),
        "-ss", str(trim_start), "-t", f"{effective_dur:.2f}", "-i", str(audio_path),
        "-c:v", "libx264", "-preset", "fast", "-crf", "20",
        "-pix_fmt", "yuv420p", "-r", "30",
        "-af", f"afade=t=out:st={fade_start:.2f}:d=1.2",
        "-c:a", "aac", "-b:a", "192k",
        str(output_mp4)
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"✅ Built vocal-synced video: {output_mp4} (Final duration: {effective_dur:.1f}s)")


def prepare_test_kit():
    TEST_DIR.mkdir(parents=True, exist_ok=True)
    frames_dir = TEST_DIR / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)

    msgs = SAMPLE_THREAD["messages"]
    cover_frame = frames_dir / "cover_frame.png"
    render_imessage_frame(
        hook_text=SAMPLE_THREAD["hook"],
        contact_name=SAMPLE_THREAD["contact_name"],
        messages_up_to=msgs[:4],
        output_path=str(cover_frame),
        cover_badge_text="CASUAL BBQ INVOICE"
    )

    frame_paths = []
    for i in range(1, len(msgs) + 1):
        fp = frames_dir / f"frame_{i:02d}.png"
        render_imessage_frame(
            hook_text=SAMPLE_THREAD["hook"],
            contact_name=SAMPLE_THREAD["contact_name"],
            messages_up_to=msgs[:i],
            output_path=str(fp)
        )
        frame_paths.append(fp)

    # Note: Using [Verse 1]..[Verse 6] (no [Chorus] label!) prevents Lyria/Suno from repeating Text 3 out of order!
    lyrics_block = (
        "[Verse 1 - Female Vocal]\n"
        "Hey! Hope you had fun at my backyard B-B-Q yesterday!\n"
        "Please Venmo me eighteen dollars and forty-two cents by noon today!\n\n"
        "[Verse 2 - Male Vocal]\n"
        "Wait, eighteen forty-two for what?!\n"
        "I brought a twelve-pack of craft beer and a bowl of guacamole!\n\n"
        "[Verse 3 - Female Vocal, Dramatic Belting]\n"
        "Six-fifty for your Costco burger patty!\n"
        "Four ninety-two for one slice of birthday cake!\n"
        "And seven dollars flat for patio chair rental\n"
        "And ambient backyard electricity!\n\n"
        "[Verse 4 - Male Vocal]\n"
        "Did you just bill me seven dollars\n"
        "For sitting in a plastic lawn chair in the sun?!\n\n"
        "[Verse 5 - Female Vocal]\n"
        "My husband ran the Bluetooth speaker for four whole hours\n"
        "And electricity isn't free!\n"
        "Also if you didn't eat the cake frosting\n"
        "It is still four ninety-two!\n\n"
        "[Verse 6 - Male Vocal, Triumphant Finale]\n"
        "I'm deducting twenty-five dollars for my guacamole and my appearance fee!\n"
        "You now owe me six dollars and fifty-eight cents!\n"
        "Please pay by noon, smiley face!"
    )

    (TEST_DIR / "PROMPTS.md").write_text(lyrics_block, encoding="utf-8")

    targets = [
        ("suno_v1.mp3", "test_suno_v1.mp4"),
        ("suno.mp3", "test_suno.mp4"),
        ("lyria.mp3", "test_lyria.mp4"),
        ("elevenlabs_v1.mp3", "test_elevenlabs.mp4"),
        ("elevenlabs_v2.mp3", "test_elevenlabs_v2.mp4"),
    ]
    for src_name, out_name in targets:
        cand = TEST_DIR / src_name
        if cand.exists():
            build_song_video(cand, TEST_DIR / out_name, frame_paths, cover_frame_path=cover_frame)


def render_story_from_json(json_path: Path):
    story = json.loads(Path(json_path).read_text(encoding="utf-8"))
    out_dir = TEST_DIR / f"{story.get('id', 'story')}_frames"
    out_dir.mkdir(parents=True, exist_ok=True)

    msgs = story["messages"]
    
    # Generate Cover Frame (t=0.0s) with active messages in background + TikTok red badge
    cover_frame = out_dir / "cover_frame.png"
    cover_title = story.get("cover_title") or story.get("title", "").upper()
    render_imessage_frame(
        hook_text=story["hook"],
        contact_name=story["contact_name"],
        messages_up_to=msgs[:4],
        output_path=str(cover_frame),
        cover_badge_text=cover_title
    )

    frame_paths = []
    for i in range(1, len(msgs) + 1):
        fp = out_dir / f"frame_{i:02d}.png"
        render_imessage_frame(
            hook_text=story["hook"],
            contact_name=story["contact_name"],
            messages_up_to=msgs[:i],
            output_path=str(fp)
        )
        frame_paths.append(fp)

    audio_path = Path(story["audio_file"])
    output_mp4 = Path(story["output_file"])
    build_song_video(audio_path, output_mp4, frame_paths, cover_frame_path=cover_frame, messages=msgs)
    print(f"🎉 Fully rendered story to: {output_mp4}")


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--story":
        render_story_from_json(Path(sys.argv[2]))
    else:
        prepare_test_kit()
