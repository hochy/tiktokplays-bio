#!/usr/bin/env python3
"""
Unified Daily Rolling Content Autopilot (VM-Restart Persistent)
Manages all 4 pipelines end-to-end with zero extra API cost:
  1. @tiktokplaygames — Reddit Drama Shorts (TikTok + YouTube Shorts, 3/day Sun-Fri, 2/day Sat)
                        + 16:9 YouTube Compilations (every 10 shorts)
  2. @fourlights_main — Workplace Email Drama (1/day @ 3:00 PM CST)
  3. @fourlights_main — Texts After Dark (1/day @ 4:00 PM CST)
  4. @fourlights_main — Pop-Punk Suno Songs (2/day @ 12:00 PM & 7:00 PM CST, staggered 2/day after 12 PM Suno reset)

Usage:
  python3 toolkit/daily_autopilot.py                           # Rolling 8-day buffer (default for daily timer)
  python3 toolkit/daily_autopilot.py --horizon-date 2026-12-13 # Catch-up full week through 12/13
  python3 toolkit/daily_autopilot.py --skip-suno               # Skip Suno generation
  python3 toolkit/daily_autopilot.py --render-only             # Generate + render without scheduling
"""

import argparse
import datetime
import fcntl
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

TOOLKIT_DIR = Path(__file__).resolve().parent
ROOT_DIR = TOOLKIT_DIR.parent
sys.path.insert(0, str(TOOLKIT_DIR))

VENV_PYTHON = TOOLKIT_DIR / "venv" / "bin" / "python3"
PYTHON_BIN = str(VENV_PYTHON) if VENV_PYTHON.exists() else sys.executable

STATE_FILE = ROOT_DIR / "stories" / "autopilot_state.json"
AUTO_STORIES_DIR = ROOT_DIR / "stories" / "auto"
SUNO_STORIES_DIR = ROOT_DIR / "stories" / "text_songs"
LOCK_FILE = Path("/tmp/daily_content_autopilot.lock")

PHONESHARE_LINK = Path("/home/jeremy/PhoneShare")
PHONESHARE_USB = Path("/mnt/usb/PhoneShare")
LOG_FILE = Path("/mnt/usb/PhoneShare/daily_autopilot.log")

SHORTS_OUT_DIR = Path("/home/jeremy/PhoneShare/youtube_shorts_batch")
COMPS_OUT_DIR = Path("/home/jeremy/PhoneShare/youtube_compilations")
EMAIL_OUT_DIR = Path("/home/jeremy/PhoneShare/email_drama_auto")
TEXTS_OUT_DIR = Path("/home/jeremy/PhoneShare/texts_after_dark")
SUNO_OUT_DIR = Path("/home/jeremy/PhoneShare/text_song_test")

FLOOR_DATE_MAIN = datetime.date(2026, 12, 6)   # Current batches scheduled through Sat Dec 5
FLOOR_DATE_TEXTS = datetime.date(2026, 12, 5)  # Texts After Dark batch 2 ended Fri Dec 4


def log(msg: str):
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    try:
        LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except Exception:
        pass


def ensure_storage_and_chrome(need_chrome: bool = True):
    """Self-healing preflight after VM restarts."""
    # 1. Ensure USB drive mounted
    if not (Path("/mnt/usb/keen-rutherford").exists() and PHONESHARE_USB.exists()):
        log("⚠️ /mnt/usb not mounted — attempting udisksctl mount /dev/sdb1...")
        subprocess.run(["udisksctl", "mount", "-b", "/dev/sdb1"], check=False)
        time.sleep(2)
    if not PHONESHARE_USB.exists():
        raise RuntimeError("/mnt/usb/PhoneShare is not mounted! Cannot proceed.")

    # 2. Ensure /home/jeremy/PhoneShare symlink points to /mnt/usb/PhoneShare
    if PHONESHARE_LINK.is_symlink():
        if PHONESHARE_LINK.resolve() != PHONESHARE_USB.resolve():
            PHONESHARE_LINK.unlink()
            PHONESHARE_LINK.symlink_to(PHONESHARE_USB)
            log("🔧 Repaired /home/jeremy/PhoneShare symlink.")
    elif not PHONESHARE_LINK.exists():
        PHONESHARE_LINK.symlink_to(PHONESHARE_USB)
        log("🔧 Created /home/jeremy/PhoneShare -> /mnt/usb/PhoneShare symlink.")

    # 3. Ensure directories exist
    for d in [AUTO_STORIES_DIR / "reddit_shorts", AUTO_STORIES_DIR / "email_drama",
              AUTO_STORIES_DIR / "texts_after_dark", SHORTS_OUT_DIR / "covers",
              COMPS_OUT_DIR, EMAIL_OUT_DIR, TEXTS_OUT_DIR, SUNO_OUT_DIR]:
        d.mkdir(parents=True, exist_ok=True)

    # 4. Ensure Chrome CDP is running on port 9222
    if need_chrome:
        try:
            with urllib.request.urlopen("http://127.0.0.1:9222/json/version", timeout=3) as r:
                if r.status == 200:
                    return
        except Exception:
            pass

        log("🌐 Starting dedicated automation Chrome on port 9222...")
        env = os.environ.copy()
        env.setdefault("DISPLAY", ":0")
        subprocess.Popen(
            [
                "/opt/google/chrome/chrome",
                "--ozone-platform=x11",
                "--remote-allow-origins=*",
                "--remote-debugging-port=9222",
                "--user-data-dir=/home/jeremy/.config/google-chrome-remote",
                "--restore-last-session",
            ],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            env=env,
            start_new_session=True,
        )
        for _ in range(15):
            time.sleep(1)
            try:
                with urllib.request.urlopen("http://127.0.0.1:9222/json/version", timeout=2) as r:
                    if r.status == 200:
                        log("✅ Chrome CDP ready on port 9222.")
                        time.sleep(4)
                        return
            except Exception:
                continue
        log("⚠️ Warning: Chrome CDP did not respond on 9222 within 15s.")


def collect_existing_titles() -> list[str]:
    """Gather titles from previous batches so new stories never repeat old topics."""
    titles = []
    # Reddit batches 1-10
    for p in sorted(TOOLKIT_DIR.glob("batch_stories_*.json")):
        try:
            for item in json.loads(p.read_text(encoding="utf-8")):
                if item.get("title"):
                    titles.append(item["title"])
        except Exception:
            pass
    # Texts After Dark
    for p in sorted((ROOT_DIR / "stories" / "texts_after_dark").glob("*.json")):
        try:
            for item in json.loads(p.read_text(encoding="utf-8")):
                if item.get("title"):
                    titles.append(item["title"])
        except Exception:
            pass
    # Suno songs
    for p in sorted(SUNO_STORIES_DIR.glob("story_*.json")):
        try:
            item = json.loads(p.read_text(encoding="utf-8"))
            if item.get("title"):
                titles.append(item["title"])
        except Exception:
            pass
    # Email drama schedules
    for p in sorted(Path("/home/jeremy/PhoneShare").glob("email_drama_batch*/*schedule*.json")):
        try:
            for item in json.loads(p.read_text(encoding="utf-8")):
                if item.get("title"):
                    titles.append(item["title"])
        except Exception:
            pass
    return list(dict.fromkeys(titles))


def load_state() -> dict:
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))

    state = {
        "counters": {
            "next_short_num": 201,
            "next_comp_vol": 21,
            "next_email_num": 34,
            "next_texts_num": 14,
            "next_song_num": 91,
        },
        "used_titles": collect_existing_titles(),
        "reddit_shorts": {},     # id -> item dict
        "compilations": {},      # vol_N -> item dict
        "email_drama": {},       # id -> item dict
        "texts_after_dark": {},  # id -> item dict
        "suno_songs": {},        # id -> item dict
    }
    save_state(state)
    return state


def save_state(state: dict):
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    tmp = STATE_FILE.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(state, indent=2), encoding="utf-8")
    tmp.replace(STATE_FILE)


def date_range(start_d: datetime.date, end_d: datetime.date) -> list[datetime.date]:
    days = []
    cur = start_d
    while cur <= end_d:
        days.append(cur)
        cur += datetime.timedelta(days=1)
    return days


def slugify(text: str, max_len: int = 40) -> str:
    return re.sub(r"[^a-zA-Z0-9]+", "_", text[:max_len]).strip("_").lower()


def normalize_suno_story_json(json_path: Path, item_id: str) -> dict:
    """Ensure older story_77..90 JSONs have all fields expected by text_song_engine.py."""
    data = json.loads(json_path.read_text(encoding="utf-8"))
    changed = False
    if "hook" not in data:
        data["hook"] = data.get("hook_sub") or data.get("title") or "Unhinged Text Thread"
        changed = True
    if "cover_title" not in data:
        data["cover_title"] = (data.get("title") or item_id).upper()
        changed = True
    if "contact_name" not in data:
        # Derive a clean contact name from hook_sub/title or default
        data["contact_name"] = "Neighbor" if "neighbor" in str(data.get("title", "")).lower() else "Drama Contact"
        changed = True
    if "style_prompt" not in data:
        data["style_prompt"] = data.get("style", "driving 2000s skate punk, crunchy power chords, punchy bassline, male vocals, fast 152 BPM, immediate vocals no intro")
        changed = True
    if "audio_file" not in data:
        data["audio_file"] = str(SUNO_OUT_DIR / f"{item_id}_suno.mp3")
        changed = True
    if "output_file" not in data:
        data["output_file"] = str(SUNO_OUT_DIR / f"{item_id}_video.mp4")
        changed = True
    for m in data.get("messages", []):
        if "anchors" not in m:
            words = re.findall(r"[a-zA-Z]{4,}", m.get("text", "").lower())
            m["anchors"] = words[:6] if words else ["hey"]
            changed = True
    if changed:
        json_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return data


# ==============================================================================
# PHASE 1: STORY GENERATION FOR MISSING DATES THROUGH HORIZON
# ==============================================================================
def phase_generate_stories(state: dict, horizon_date: datetime.date):
    from llm_story_gen import (
        generate_reddit_shorts,
        generate_email_drama,
        generate_texts_after_dark,
        generate_suno_song,
    )

    today = datetime.date.today()
    start_main = max(FLOOR_DATE_MAIN, today)
    start_texts = max(FLOOR_DATE_TEXTS, today)

    # --- 1A. Reddit Drama Shorts (@tiktokplaygames) ---
    existing_reddit_dates = {}
    for it in state["reddit_shorts"].values():
        existing_reddit_dates.setdefault(it["date_iso"], []).append(it)

    for d in date_range(start_main, horizon_date):
        d_iso = d.isoformat()
        is_sat = (d.weekday() == 5)
        slots = [("10", "00", "10:00 AM"), ("16", "00", "4:00 PM")] if is_sat else [
            ("09", "00", "9:00 AM"), ("14", "00", "2:00 PM"), ("19", "30", "7:30 PM")
        ]
        if len(existing_reddit_dates.get(d_iso, [])) >= len(slots):
            continue

        needed = len(slots) - len(existing_reddit_dates.get(d_iso, []))
        start_num = state["counters"]["next_short_num"]
        log(f"✍️ Generating {needed} Reddit Drama Shorts for {d_iso} (short_{start_num}..short_{start_num + needed - 1})...")
        stories = generate_reddit_shorts(needed, start_num, state["used_titles"])

        used_slots = {(x["hour"], x["min"]) for x in existing_reddit_dates.get(d_iso, [])}
        open_slots = [s for s in slots if (s[0], s[1]) not in used_slots]

        for story, (hh, mm, yt_time) in zip(stories, open_slots):
            sid = story["id"]
            vol_num = state["counters"]["next_comp_vol"] + ((int(sid.split("_")[1]) - 201) // 10)
            yt_date = d.strftime("%b %-d, %Y")
            story["schedule"] = {
                "date_iso": d_iso,
                "yt_date": yt_date,
                "yt_time": yt_time,
                "day": d.day,
                "vol": f"Vol. {vol_num}",
                "related_vol": vol_num,
                "tt_day": d.day,
                "tt_hour": hh,
                "tt_min": mm,
            }
            story["related_vol"] = vol_num
            story_path = AUTO_STORIES_DIR / "reddit_shorts" / f"{sid}.json"
            story_path.write_text(json.dumps(story, indent=2), encoding="utf-8")

            tags_str = " ".join(story.get("tags", ["#shorts", "#reddit", "#instantkarma"]))
            caption = f"{story['title'][:150]} {tags_str}"
            state["reddit_shorts"][sid] = {
                "id": sid,
                "title": story["title"],
                "date_iso": d_iso,
                "yt_date": yt_date,
                "yt_time": yt_time,
                "hour": hh,
                "min": mm,
                "related_vol": vol_num,
                "story_json": str(story_path),
                "file_path": str(SHORTS_OUT_DIR / f"{sid}_{slugify(story['title'])}.mp4"),
                "raw_file_path": str(SHORTS_OUT_DIR / f"{sid}.mp4"),
                "caption": caption,
                "yt_description": f"{story['title']}\n\nFull 15-Minute No-Parts Compilation on our channel (Vol. {vol_num})!\n\n{tags_str}",
                "rendered": False,
                "scheduled_tt": False,
                "scheduled_yt": False,
            }
            state["used_titles"].append(story["title"])
            state["counters"]["next_short_num"] += 1
        save_state(state)

    # --- 1B. Workplace Email Drama (@fourlights_main) ---
    existing_email_dates = {it["date_iso"] for it in state["email_drama"].values()}
    for d in date_range(start_main, horizon_date):
        d_iso = d.isoformat()
        if d_iso in existing_email_dates:
            continue
        num = state["counters"]["next_email_num"]
        day_name = d.strftime("%A")
        log(f"✍️ Generating Workplace Email Drama email_{num} for {d_iso} ({day_name})...")
        story = generate_email_drama(num, day_name, state["used_titles"])
        story["day"] = d.day
        story["date_iso"] = d_iso
        story_path = AUTO_STORIES_DIR / "email_drama" / f"email_{num}.json"
        story_path.write_text(json.dumps(story, indent=2), encoding="utf-8")

        out_mp4 = EMAIL_OUT_DIR / f"email_{num}_{slugify(story['title'])}.mp4"
        state["email_drama"][story["id"]] = {
            "id": story["id"],
            "title": story["title"],
            "date_iso": d_iso,
            "hour": "15",
            "min": "00",
            "story_json": str(story_path),
            "file_path": str(out_mp4),
            "caption": story["tiktok_caption"],
            "rendered": False,
            "scheduled_tt": False,
        }
        state["used_titles"].append(story["title"])
        state["counters"]["next_email_num"] += 1
        save_state(state)

    # --- 1C. Texts After Dark (@fourlights_main) ---
    existing_texts_dates = {it["date_iso"] for it in state["texts_after_dark"].values()}
    for d in date_range(start_texts, horizon_date):
        d_iso = d.isoformat()
        if d_iso in existing_texts_dates:
            continue
        num = state["counters"]["next_texts_num"]
        day_name = d.strftime("%A")
        log(f"✍️ Generating Texts After Dark texts_{num:02d} for {d_iso} ({day_name})...")
        story = generate_texts_after_dark(num, day_name, state["used_titles"])
        story["date_iso"] = d_iso
        story_path = AUTO_STORIES_DIR / "texts_after_dark" / f"{story['id']}.json"
        story_path.write_text(json.dumps(story, indent=2), encoding="utf-8")

        out_mp4 = TEXTS_OUT_DIR / story["id"] / f"{story['id']}.mp4"
        state["texts_after_dark"][story["id"]] = {
            "id": story["id"],
            "title": story["title"],
            "date_iso": d_iso,
            "hour": "16",
            "min": "00",
            "story_json": str(story_path),
            "file_path": str(out_mp4),
            "caption": story["tiktok_caption"],
            "rendered": False,
            "scheduled_tt": False,
        }
        state["used_titles"].append(story["title"])
        state["counters"]["next_texts_num"] += 1
        save_state(state)

    # --- 1D. Pop-Punk Suno Songs (@fourlights_main, 2/day @ 12:00 & 19:00 CST) ---
    # First seed any unrendered pre-written Batch 7 songs (story_77..90) into the queue
    existing_song_dates = {}
    for it in state["suno_songs"].values():
        existing_song_dates.setdefault(it["date_iso"], []).append(it)

    prewritten_pool = []
    for n in range(77, 91):
        sid = f"story_{n}"
        if sid in state["suno_songs"]:
            continue
        cand = SUNO_STORIES_DIR / f"{sid}.json"
        if cand.exists():
            prewritten_pool.append((sid, cand))

    for d in date_range(start_main, horizon_date):
        d_iso = d.isoformat()
        slots = [("12", "00"), ("19", "00")]
        used = {(x["hour"], x["min"]) for x in existing_song_dates.get(d_iso, [])}
        open_slots = [s for s in slots if s not in used]
        for hh, mm in open_slots:
            if prewritten_pool:
                sid, json_path = prewritten_pool.pop(0)
                data = normalize_suno_story_json(json_path, sid)
                caption = data.get("tiktok_caption") or f"{data['title']} 🎸🔥 Drop a follow for daily pop-punk text battles! #poppunk #textsong #storytime #pettyrevenge #drama"
            else:
                num = state["counters"]["next_song_num"]
                sid = f"story_{num}"
                log(f"✍️ Generating Pop-Punk Suno Song {sid} for {d_iso} @ {hh}:{mm}...")
                data = generate_suno_song(num, state["used_titles"])
                json_path = SUNO_STORIES_DIR / f"{sid}.json"
                json_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
                data = normalize_suno_story_json(json_path, sid)
                caption = data.get("tiktok_caption") or f"{data['title']} 🎸🔥 #poppunk #textsong #storytime #pettyrevenge #drama"
                state["used_titles"].append(data["title"])
                state["counters"]["next_song_num"] += 1

            state["suno_songs"][sid] = {
                "id": sid,
                "title": data["title"],
                "date_iso": d_iso,
                "hour": hh,
                "min": mm,
                "story_json": str(json_path),
                "audio_file": data["audio_file"],
                "file_path": data["output_file"],
                "caption": caption,
                "rendered": Path(data["output_file"]).exists(),
                "scheduled_tt": False,
            }
            existing_song_dates.setdefault(d_iso, []).append(state["suno_songs"][sid])
            save_state(state)


# ==============================================================================
# PHASE 2: ZERO-COST VIDEO RENDERING
# ==============================================================================
def phase_render_videos(state: dict, skip_suno: bool = False, max_suno_per_run: int = 2):
    # --- 2A. Render Reddit Drama Shorts ---
    pending_shorts = [it for it in state["reddit_shorts"].values() if not it.get("rendered") or not Path(it["file_path"]).exists()]
    if pending_shorts:
        log(f"🎬 Rendering {len(pending_shorts)} pending Reddit Drama Shorts...")
        from automated_video_engine import build_automated_video, load_env
        from background_manager import get_background
        load_env()

        for idx, it in enumerate(pending_shorts):
            story = json.loads(Path(it["story_json"]).read_text(encoding="utf-8"))
            raw_mp4 = Path(it["raw_file_path"])
            slug_mp4 = Path(it["file_path"])
            cover_png = SHORTS_OUT_DIR / "covers" / f"{it['id']}_cover.png"

            if not raw_mp4.exists():
                num_seed = int(re.sub(r"\D", "", it["id"]) or idx)
                chosen_bg = get_background("vertical", seed_index=num_seed)
                # Probe background duration for dynamic offset
                try:
                    dur_str = subprocess.check_output([
                        "ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=noprint_wrappers=1:nokey=1", str(chosen_bg)
                    ], text=True).strip()
                    bg_dur = float(dur_str)
                except Exception:
                    bg_dur = 120.0
                safe_max = max(10.0, bg_dur - 10.0)
                bg_offset = round((17.3 * (num_seed + 1) + (abs(hash(it["id"])) % 43)) % safe_max, 1)

                log(f"  [{idx+1}/{len(pending_shorts)}] Rendering {it['id']}: {it['title'][:50]}...")
                voices_to_try = [story.get("voice", "en-US-BrianNeural"), "en-US-BrianNeural", "en-US-ChristopherNeural"]
                last_err = None
                for attempt, try_voice in enumerate(voices_to_try, start=1):
                    try:
                        build_automated_video(
                            story_data=story,
                            output_filename=str(raw_mp4),
                            voice=try_voice,
                            engine="edge",
                            caption_style="white_shadow",
                            include_intro=True,
                            bg_offset=bg_offset,
                            bg_video=str(chosen_bg),
                            bg_index=num_seed,
                        )
                        last_err = None
                        break
                    except Exception as e:
                        last_err = e
                        log(f"  ⚠️ Attempt {attempt} failed for {it['id']} ({try_voice}): {e}. Retrying...")
                        time.sleep(3)
                if last_err is not None:
                    log(f"  ❌ Skipping {it['id']} after 3 failed attempts: {last_err}")
                    continue
            if raw_mp4.exists() and not slug_mp4.exists():
                shutil.copy2(raw_mp4, slug_mp4)
            it["rendered"] = slug_mp4.exists()
            save_state(state)

    # --- 2B. Render 16:9 YouTube Compilations (every 10 rendered shorts) ---
    all_shorts_sorted = sorted(
        state["reddit_shorts"].values(),
        key=lambda x: int(re.sub(r"\D", "", x["id"]) or 0)
    )
    # Group into chunks of 10 starting at short_201 (Vol 21), short_211 (Vol 22), ...
    for chunk_idx in range(0, len(all_shorts_sorted), 10):
        chunk = all_shorts_sorted[chunk_idx : chunk_idx + 10]
        if len(chunk) < 10 or not all(x.get("rendered") for x in chunk):
            continue
        vol_num = 21 + (chunk_idx // 10)
        vol_key = f"vol_{vol_num}"
        comp_mp4 = COMPS_OUT_DIR / f"reddit_stories_compilation_vol{vol_num}.mp4"
        thumb_png = COMPS_OUT_DIR / f"thumbnail_vol{vol_num}.png"

        if vol_key not in state["compilations"]:
            first_story = json.loads(Path(chunk[0]["story_json"]).read_text(encoding="utf-8"))
            state["compilations"][vol_key] = {
                "id": vol_key,
                "vol": vol_num,
                "short_ids": [x["id"] for x in chunk],
                "title": f"Best of Revenge & Entitled People Stories (12 Min Compilation) - No Parts | Vol. {vol_num}",
                "description": f"10 full viral Reddit revenge & malicious compliance stories back-to-back with zero cliffhangers or Part 2s!\n\nFeaturing: {first_story['title']}\n\n#redditstories #maliciouscompliance #pettyrevenge #compilation",
                "file_path": str(comp_mp4),
                "thumb_path": str(thumb_png),
                "rendered": comp_mp4.exists(),
                "published_yt": False,
            }
            save_state(state)

        comp_entry = state["compilations"][vol_key]
        if not comp_entry.get("rendered") or not comp_mp4.exists():
            log(f"🎬 Rendering 16:9 Compilation Vol. {vol_num} ({chunk[0]['id']}..{chunk[-1]['id']})...")
            tmp_bundle = Path(f"/tmp/comp_bundle_vol{vol_num}.json")
            bundle_stories = [json.loads(Path(x["story_json"]).read_text(encoding="utf-8")) for x in chunk]
            for bs in bundle_stories:
                if bs.get("voice") in ("en-US-AndrewNeural", "en-US-AvaNeural"):
                    bs["voice"] = "en-US-BrianNeural" if "Andrew" in bs["voice"] else "en-US-AriaNeural"
            tmp_bundle.write_text(json.dumps(bundle_stories, indent=2), encoding="utf-8")

            try:
                subprocess.run([
                    PYTHON_BIN, str(TOOLKIT_DIR / "longform_compilation_runner.py"),
                    "--vol", str(vol_num),
                    "--start-idx", "0",
                    "--count", "10",
                    "--stories-file", str(tmp_bundle),
                    "--engine", "edge",
                ], check=True)

                from thumbnail_generator_16_9 import generate_compilation_thumbnail
                generate_compilation_thumbnail(
                    subreddit=bundle_stories[0].get("subreddit", "r/maliciouscompliance"),
                    title_hook=bundle_stories[0].get("title", ""),
                    duration_badge="12 MIN COMPILATION",
                    vol_str=f"VOL. {vol_num} • NO PARTS",
                    output_path=str(thumb_png),
                )
                comp_entry["rendered"] = comp_mp4.exists()
                save_state(state)
            except Exception as e:
                log(f"⚠️ Compilation Vol. {vol_num} render error: {e}")

    # --- 2C. Render Workplace Email Drama ---
    pending_emails = [it for it in state["email_drama"].values() if not it.get("rendered") or not Path(it["file_path"]).exists()]
    if pending_emails:
        log(f"📧 Rendering {len(pending_emails)} pending Workplace Email Drama videos...")
        import generate_email_drama_batch5 as email_eng

        for idx, it in enumerate(pending_emails):
            try:
                story = json.loads(Path(it["story_json"]).read_text(encoding="utf-8"))
                out_mp4 = Path(it["file_path"])
                work_dir = EMAIL_OUT_DIR / f"temp_{it['id']}"
                work_dir.mkdir(parents=True, exist_ok=True)
                log(f"  [{idx+1}/{len(pending_emails)}] Rendering {it['id']}: {it['title'][:50]}...")

                segs = []
                for s_idx, slide in enumerate(story["slides"], start=1):
                    png_path = work_dir / f"slide_{s_idx}.png"
                    aud_path = work_dir / f"audio_{s_idx}.mp3"
                    seg_mp4 = work_dir / f"seg_{s_idx}.mp4"
                    email_eng.render_html_slide(slide, str(png_path))
                    for try_v in [slide["voice"], "en-US-GuyNeural", "en-US-AriaNeural"]:
                        try:
                            email_eng.generate_speech(slide["speech_text"], try_v, str(aud_path))
                            break
                        except Exception:
                            time.sleep(2)
                    dur = email_eng.get_audio_duration(str(aud_path)) + 0.8
                    vf = (
                        f"scale=1080:1920,zoompan=z='min(zoom+0.0003,1.03)':d={int(dur*30)}:"
                        f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30,format=yuv420p"
                    )
                    subprocess.run([
                        "ffmpeg", "-y",
                        "-loop", "1", "-t", str(dur), "-i", str(png_path),
                        "-i", str(aud_path),
                        "-vf", vf,
                        "-c:v", "libx264", "-preset", "fast", "-crf", "18",
                        "-c:a", "aac", "-b:a", "192k", "-shortest", str(seg_mp4)
                    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    segs.append(str(seg_mp4))

                concat_txt = work_dir / "concat.txt"
                concat_txt.write_text("\n".join(f"file '{s}'" for s in segs) + "\n", encoding="utf-8")
                subprocess.run([
                    "ffmpeg", "-y", "-f", "concat", "-safe", "0",
                    "-i", str(concat_txt), "-c", "copy", str(out_mp4)
                ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                shutil.rmtree(work_dir, ignore_errors=True)
                it["rendered"] = out_mp4.exists()
                save_state(state)
            except Exception as e:
                log(f"  ⚠️ Email Drama render error ({it['id']}): {e}")

    # --- 2D. Render Texts After Dark ---
    pending_texts = [it for it in state["texts_after_dark"].values() if not it.get("rendered") or not Path(it["file_path"]).exists()]
    if pending_texts:
        log(f"💬 Rendering {len(pending_texts)} pending Texts After Dark videos...")
        from text_after_dark_engine import run_pipeline as run_texts_pipeline

        for idx, it in enumerate(pending_texts):
            try:
                story = json.loads(Path(it["story_json"]).read_text(encoding="utf-8"))
                log(f"  [{idx+1}/{len(pending_texts)}] Rendering {it['id']}: {it['title'][:50]}...")
                res = run_texts_pipeline(story, out_base_dir=str(TEXTS_OUT_DIR), fmt="video")
                if res.get("video"):
                    it["file_path"] = res["video"]
                it["rendered"] = Path(it["file_path"]).exists()
                save_state(state)
            except Exception as e:
                log(f"  ⚠️ Texts After Dark render error ({it['id']}): {e}")

    # --- 2E. Render Pop-Punk Suno Songs (staggered max 2/day after credit reset) ---
    if not skip_suno:
        pending_songs = sorted(
            [it for it in state["suno_songs"].values() if not it.get("rendered") or not Path(it["file_path"]).exists()],
            key=lambda x: (x["date_iso"], x["hour"])
        )
        if pending_songs:
            batch = pending_songs[:max_suno_per_run]
            log(f"🎸 Processing {len(batch)} Suno Pop-Punk Songs (staggered {max_suno_per_run}/run)...")
            for it in batch:
                json_path = Path(it["story_json"])
                normalize_suno_story_json(json_path, it["id"])
                audio_path = Path(it["audio_file"])
                if not audio_path.exists():
                    proc = subprocess.run(
                        ["node", str(TOOLKIT_DIR / "cdp_unified_scheduler.js"), "generate-suno", str(json_path)],
                        capture_output=True, text=True
                    )
                    if proc.returncode != 0:
                        log(f"⚠️ Suno generation stopped for {it['id']}: {(proc.stderr or proc.stdout).strip()[-250:]}")
                        break
                if audio_path.exists() and not Path(it["file_path"]).exists():
                    subprocess.run([
                        PYTHON_BIN, str(TOOLKIT_DIR / "text_song_engine.py"), "--story", str(json_path)
                    ], check=True)
                it["rendered"] = Path(it["file_path"]).exists()
                save_state(state)


# ==============================================================================
# PHASE 3: MULTI-ACCOUNT, MULTI-PLATFORM SCHEDULING
# ==============================================================================
def phase_schedule(state: dict, backlog_yt: int = 4):
    today = datetime.date.today()
    max_tt_date = today + datetime.timedelta(days=10)

    # Check auth first
    auth_proc = subprocess.run(
        ["node", str(TOOLKIT_DIR / "cdp_unified_scheduler.js"), "check-auth"],
        capture_output=True, text=True
    )
    try:
        auth = json.loads(auth_proc.stdout.strip().splitlines()[-1])
    except Exception:
        auth = {}
    log(f"🔐 Browser Auth Status (port 9222): {json.dumps(auth)}")

    # --- 3A. @fourlights_main (Email Drama + Texts After Dark + Suno Songs) ---
    fl_queue = []
    for bucket in ["email_drama", "texts_after_dark", "suno_songs"]:
        for it in state[bucket].values():
            if not it.get("rendered") or it.get("scheduled_tt"):
                continue
            d = datetime.date.fromisoformat(it["date_iso"])
            if today <= d <= max_tt_date and Path(it["file_path"]).exists():
                fl_queue.append((bucket, it))

    fl_queue.sort(key=lambda pair: (pair[1]["date_iso"], pair[1]["hour"], pair[1]["min"]))
    if fl_queue:
        if not auth.get("fourlights_main"):
            log(f"⚠️ @fourlights_main has {len(fl_queue)} ready videos, but is not logged in on port 9222!")
        else:
            log(f"📅 Scheduling {len(fl_queue)} videos to @fourlights_main...")
            in_json = Path("/tmp/fl_sched_in.json")
            out_json = Path("/tmp/fl_sched_out.json")
            in_json.write_text(json.dumps([it for _, it in fl_queue], indent=2), encoding="utf-8")
            subprocess.run([
                "node", str(TOOLKIT_DIR / "cdp_unified_scheduler.js"),
                "schedule-tiktok", "fourlights_main", str(in_json), str(out_json)
            ], check=False)
            if out_json.exists():
                res = json.loads(out_json.read_text(encoding="utf-8"))
                for bucket, it in fl_queue:
                    if res.get(it["id"], {}).get("ok"):
                        state[bucket][it["id"]]["scheduled_tt"] = True
                save_state(state)

    # --- 3B. @tiktokplaygames TikTok Shorts ---
    tt_queue = []
    for it in state["reddit_shorts"].values():
        if not it.get("rendered") or it.get("scheduled_tt"):
            continue
        d = datetime.date.fromisoformat(it["date_iso"])
        if today <= d <= max_tt_date and Path(it["file_path"]).exists():
            tt_queue.append(it)

    tt_queue.sort(key=lambda x: (x["date_iso"], x["hour"], x["min"]))
    if tt_queue:
        if not auth.get("tiktokplaygames"):
            log(f"⚠️ @tiktokplaygames has {len(tt_queue)} ready videos, but needs login in port-9222 Default Chrome window.")
        else:
            log(f"📅 Scheduling {len(tt_queue)} Reddit Shorts to @tiktokplaygames TikTok...")
            in_json = Path("/tmp/ttp_sched_in.json")
            out_json = Path("/tmp/ttp_sched_out.json")
            in_json.write_text(json.dumps(tt_queue, indent=2), encoding="utf-8")
            subprocess.run([
                "node", str(TOOLKIT_DIR / "cdp_unified_scheduler.js"),
                "schedule-tiktok", "tiktokplaygames", str(in_json), str(out_json)
            ], check=False)
            if out_json.exists():
                res = json.loads(out_json.read_text(encoding="utf-8"))
                for it in tt_queue:
                    if res.get(it["id"], {}).get("ok"):
                        state["reddit_shorts"][it["id"]]["scheduled_tt"] = True
                save_state(state)

    # --- 3C. @tiktokplaygames YouTube Compilations & Shorts ---
    pending_comps = [c for c in state["compilations"].values() if c.get("rendered") and not c.get("published_yt")]
    pending_yt_shorts = [
        it for it in state["reddit_shorts"].values()
        if it.get("rendered") and not it.get("scheduled_yt") and datetime.date.fromisoformat(it["date_iso"]) >= today
    ]
    if backlog_yt > 0:
        backlog_candidates = sorted(
            [
                it for it in state["reddit_shorts"].values()
                if it.get("rendered")
                and not it.get("scheduled_yt")
                and datetime.date.fromisoformat(it["date_iso"]) < today
                and Path(it["file_path"]).exists()
            ],
            key=lambda x: x["id"],
        )[:backlog_yt]
        if backlog_candidates:
            backlog_slots = ["12:00 PM", "3:00 PM", "6:00 PM", "9:00 PM"]
            for idx, it in enumerate(backlog_candidates):
                sched_day = today + datetime.timedelta(days=1 + (idx // len(backlog_slots)))
                copy_it = dict(it)
                copy_it["yt_date"] = sched_day.strftime("%b %-d, %Y")
                copy_it["yt_time"] = backlog_slots[idx % len(backlog_slots)]
                pending_yt_shorts.append(copy_it)
            log(f"📦 Adding {len(backlog_candidates)} backlog YT Shorts ({backlog_candidates[0]['id']}..{backlog_candidates[-1]['id']})...")

    if pending_comps or pending_yt_shorts:
        if not auth.get("youtube_tiktokplays"):
            log(f"⚠️ YouTube Studio has {len(pending_comps)} compilations + {len(pending_yt_shorts)} shorts ready, but needs sign-in in port-9222 Default Chrome window.")
        else:
            for c in pending_comps:
                in_j = Path(f"/tmp/yt_comp_{c['vol']}_in.json")
                out_j = Path(f"/tmp/yt_comp_{c['vol']}_out.json")
                in_j.write_text(json.dumps(c, indent=2), encoding="utf-8")
                subprocess.run([
                    "node", str(TOOLKIT_DIR / "cdp_unified_scheduler.js"),
                    "schedule-youtube-comp", str(in_j), str(out_j)
                ], check=False)
                if out_j.exists() and json.loads(out_j.read_text()).get("ok"):
                    c["published_yt"] = True
                    save_state(state)

            if pending_yt_shorts:
                pending_yt_shorts.sort(key=lambda x: (x["date_iso"], x["hour"], x["min"]))
                in_j = Path("/tmp/yt_shorts_in.json")
                out_j = Path("/tmp/yt_shorts_out.json")
                in_j.write_text(json.dumps(pending_yt_shorts, indent=2), encoding="utf-8")
                subprocess.run([
                    "node", str(TOOLKIT_DIR / "cdp_unified_scheduler.js"),
                    "schedule-youtube-shorts", str(in_j), str(out_j)
                ], check=False)
                if out_j.exists():
                    res = json.loads(out_j.read_text())
                    for it in pending_yt_shorts:
                        if res.get(it["id"], {}).get("ok"):
                            state["reddit_shorts"][it["id"]]["scheduled_yt"] = True
                    save_state(state)


def print_summary(state: dict):
    def count(bucket, flag="scheduled_tt"):
        items = list(state[bucket].values())
        return len(items), sum(1 for x in items if x.get("rendered")), sum(1 for x in items if x.get(flag))

    r_tot, r_ren, r_tt = count("reddit_shorts", "scheduled_tt")
    r_yt = sum(1 for x in state["reddit_shorts"].values() if x.get("scheduled_yt"))
    c_tot, c_ren, c_pub = count("compilations", "published_yt")
    e_tot, e_ren, e_tt = count("email_drama")
    t_tot, t_ren, t_tt = count("texts_after_dark")
    s_tot, s_ren, s_tt = count("suno_songs")

    log("===============================================================")
    log("📊 AUTOPILOT STATE SUMMARY")
    log(f"  Reddit Shorts (@tiktokplaygames): {r_tot} planned | {r_ren} rendered | {r_tt} TT sched | {r_yt} YT sched")
    log(f"  YT Compilations (16:9):           {c_tot} planned | {c_ren} rendered | {c_pub} YT published")
    log(f"  Email Drama (@fourlights_main):   {e_tot} planned | {e_ren} rendered | {e_tt} TT sched")
    log(f"  Texts After Dark (@fourlights):   {t_tot} planned | {t_ren} rendered | {t_tt} TT sched")
    log(f"  Pop-Punk Suno (@fourlights_main): {s_tot} planned | {s_ren} rendered | {s_tt} TT sched")
    log("===============================================================")


def phase_audit_health():
    """Verify live YouTube & TikTok Studio queues, draft counts, and recent views."""
    log("🩺 Running post-schedule Platform Health & Analytics Audit...")
    proc = subprocess.run(
        ["node", str(TOOLKIT_DIR / "cdp_unified_scheduler.js"), "audit-platforms"],
        capture_output=True, text=True, timeout=120
    )
    if proc.returncode != 0:
        log(f"⚠️ Health audit command failed: {(proc.stderr or proc.stdout).strip()[-200:]}")
        return
    try:
        rep = json.loads(proc.stdout.strip().splitlines()[-1])
    except Exception as e:
        log(f"⚠️ Could not parse health audit JSON: {e}")
        return

    yt_s = rep.get("youtube", {}).get("shorts") or {}
    yt_v = rep.get("youtube", {}).get("videos") or {}
    if yt_s:
        sc = yt_s.get("counts", {})
        log(f"  📺 YT Shorts: {sc.get('public',0)} public ({yt_s.get('publicViewsTotal',0)} views) | {sc.get('scheduled',0)} scheduled | {sc.get('draft',0)} drafts | {sc.get('failed',0)} failed")
        if sc.get("draft", 0) > 0 or sc.get("failed", 0) > 0:
            log(f"  🚨 ALERT: YT Shorts has {sc.get('draft',0)} drafts and {sc.get('failed',0)} failed uploads!")
    if yt_v:
        vc = yt_v.get("counts", {})
        log(f"  🎬 YT Videos: {vc.get('public',0)} public ({yt_v.get('publicViewsTotal',0)} views) | {vc.get('scheduled',0)} scheduled | {vc.get('draft',0)} drafts | {vc.get('failed',0)} failed")
        if vc.get("draft", 0) > 0 or vc.get("failed", 0) > 0:
            log(f"  🚨 ALERT: YT Videos has {vc.get('draft',0)} drafts and {vc.get('failed',0)} failed uploads!")

    for acct, info in (rep.get("tiktok") or {}).items():
        if info.get("error"):
            log(f"  ⚠️ TikTok @{acct}: {info['error']}")
        else:
            log(f"  🎵 TikTok @{acct}: {info.get('posts')} total posts | {info.get('drafts')} drafts | {info.get('visibleScheduledRows')} visible scheduled")
            if (info.get("drafts") or 0) > 0:
                log(f"  🚨 ALERT: TikTok @{acct} has {info.get('drafts')} leftover drafts!")


def main():
    parser = argparse.ArgumentParser(description="Unified Rolling Daily Content Autopilot")
    parser.add_argument("--horizon-date", help="Explicit target horizon date YYYY-MM-DD (default: today + 8 days)")
    parser.add_argument("--buffer-days", type=int, default=8, help="Rolling buffer days ahead when --horizon-date not given")
    parser.add_argument("--skip-suno", action="store_true", help="Skip Suno song generation")
    parser.add_argument("--max-suno", type=int, default=2, help="Max Suno songs to generate per run (default 2)")
    parser.add_argument("--backlog-yt", type=int, default=4, help="Max older unposted YT Shorts to drip-schedule per run (default 4)")
    parser.add_argument("--render-only", action="store_true", help="Generate & render without scheduling")
    parser.add_argument("--schedule-only", action="store_true", help="Skip generation/rendering and only schedule ready videos")
    args = parser.parse_args()

    # Exclusive lock to prevent overlapping cron + manual runs
    lock_fh = open(LOCK_FILE, "w")
    try:
        fcntl.flock(lock_fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print("Another daily_autopilot.py instance is already running. Exiting.")
        sys.exit(0)

    try:
        today = datetime.date.today()
        horizon = datetime.date.fromisoformat(args.horizon_date) if args.horizon_date else (today + datetime.timedelta(days=args.buffer_days))
        log(f"🚀 DAILY CONTENT AUTOPILOT START | Today: {today.isoformat()} | Horizon: {horizon.isoformat()}")

        ensure_storage_and_chrome(need_chrome=(not args.render_only or not args.skip_suno))
        state = load_state()

        if not args.schedule_only:
            phase_generate_stories(state, horizon)
            phase_render_videos(state, skip_suno=args.skip_suno, max_suno_per_run=args.max_suno)

        if not args.render_only:
            phase_schedule(state, backlog_yt=args.backlog_yt)
            phase_audit_health()

        print_summary(state)
        log("✅ DAILY CONTENT AUTOPILOT COMPLETE.")
    finally:
        fcntl.flock(lock_fh, fcntl.LOCK_UN)
        lock_fh.close()


if __name__ == "__main__":
    main()
