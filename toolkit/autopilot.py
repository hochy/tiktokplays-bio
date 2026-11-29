#!/usr/bin/env python3
"""
Master Content Autopilot & Multi-Platform Pipeline Orchestrator for @TiktokPlaysGames
Coordinates end-to-end autonomous video production and scheduling across YouTube Studio & TikTok Studio:
1. Story & Dynamic Slot Generation (20 curated stories)
2. Vertical Shorts Batch Rendering (Edge TTS, Option 4 captions, Reddit cards)
3. 16:9 Long-Form Compilations Rendering (Vol A & Vol B, ASS subtitles, chapters)
4. High-CTR 16:9 Compilation Thumbnail Generation
5. Background DevTools Security Daemon Management
6. YouTube Long-Form Compilation Publishing (Public anchor videos)
7. YouTube Shorts Scheduling (With Related Video link cards)
8. TikTok Studio Shorts Scheduling (Full narrative captions + niche hashtags)
9. Health Audit & Pipeline Execution Summary
"""

import os
import sys
import json
import time
import signal
import atexit
import argparse
import subprocess
from pathlib import Path

TOOLKIT_DIR = Path(__file__).parent.resolve()
sys.path.insert(0, str(TOOLKIT_DIR))

VENV_PYTHON = TOOLKIT_DIR / "venv" / "bin" / "python3"
PYTHON_BIN = str(VENV_PYTHON) if VENV_PYTHON.exists() else sys.executable

from generate_batch_stories import build_batch_file
from thumbnail_generator_16_9 import generate_compilation_thumbnail

OUTPUT_SHORTS_DIR = Path("/home/jeremy/PhoneShare/youtube_shorts_batch")
OUTPUT_COMPS_DIR = Path("/home/jeremy/PhoneShare/youtube_compilations")

_daemon_proc = None

def cleanup_daemon():
    global _daemon_proc
    if _daemon_proc and _daemon_proc.poll() is None:
        print("\n🧹 Stopping background auto_allow_devtools daemon...")
        try:
            _daemon_proc.terminate()
            _daemon_proc.wait(timeout=3)
        except Exception:
            _daemon_proc.kill()
        print("✅ Daemon stopped.")

atexit.register(cleanup_daemon)

def start_auto_allow_daemon():
    global _daemon_proc
    if _daemon_proc and _daemon_proc.poll() is None:
        return
    daemon_script = TOOLKIT_DIR / "auto_allow_devtools.py"
    print(f"\n🛡️ Starting background DevTools Auto-Allow daemon ({daemon_script.name})...")
    _daemon_proc = subprocess.Popen(
        [PYTHON_BIN, str(daemon_script)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        preexec_fn=os.setsid
    )
    time.sleep(1.5)
    if _daemon_proc.poll() is None:
        print("✅ Auto-Allow daemon is active.")
    else:
        print("⚠️ Warning: Auto-Allow daemon exited early.")

def run_cmd(cmd, description=""):
    print(f"\n{'='*60}")
    if description:
        print(f"▶️ {description}")
    print(f"Command: {' '.join(cmd) if isinstance(cmd, list) else cmd}")
    print(f"{'='*60}")
    
    t0 = time.time()
    res = subprocess.run(cmd, check=True)
    elapsed = time.time() - t0
    print(f"⏱️ Finished in {elapsed:.1f}s")
    return res

def run_autopilot(batch_num: int, start_date: str, force_render: bool = False,
                  skip_stories: bool = False, skip_render_shorts: bool = False,
                  skip_render_comps: bool = False, skip_upload_comps: bool = False,
                  skip_sched_yt: bool = False, skip_sched_tt: bool = False):
    
    t_start = time.time()
    vol_a = (batch_num - 1) * 2 + 1
    vol_b = (batch_num - 1) * 2 + 2
    first_short_id = f"short_{(batch_num - 1) * 20 + 1}"
    last_short_id = f"short_{batch_num * 20}"

    print("\n" + "#"*65)
    print(f"🤖 AUTOPILOT LAUNCH: BATCH {batch_num}")
    print(f"📅 Start Date: {start_date} (Sunday)")
    print(f"🎬 Shorts Range: {first_short_id} to {last_short_id} (20 Videos)")
    print(f"📦 Long-Form Anchor Compilations: Vol. {vol_a} & Vol. {vol_b}")
    print("#"*65 + "\n")

    # PHASE 1: Story Generation
    stories_file = TOOLKIT_DIR / f"batch_stories_batch{batch_num}_20.json"
    if not skip_stories:
        print(f"--- [PHASE 1/7] Generating Batch {batch_num} Curated Stories ---")
        stories_file = build_batch_file(batch_num=batch_num, start_date_str=start_date)
    else:
        print(f"⏩ [PHASE 1/7] Skipping Story Generation (Using existing {stories_file.name})")

    meta_file = OUTPUT_SHORTS_DIR / f"shorts_batch{batch_num}_metadata.json"

    # PHASE 2: Render 20 Vertical Shorts
    if not skip_render_shorts:
        print(f"\n--- [PHASE 2/7] Rendering 20 Vertical Shorts ({first_short_id} - {last_short_id}) ---")
        cmd_render_shorts = [
            PYTHON_BIN,
            str(TOOLKIT_DIR / "batch_render_shorts.py"),
            "--stories-file", str(stories_file),
            "--engine", "edge"
        ]
        if force_render:
            cmd_render_shorts.append("--force")
        run_cmd(cmd_render_shorts, f"Rendering 20 Vertical Shorts for Batch {batch_num}")
    else:
        print("\n⏩ [PHASE 2/7] Skipping Vertical Shorts Rendering")

    # PHASE 3: Render 2 Long-Form Compilations & Thumbnails
    if not skip_render_comps:
        print(f"\n--- [PHASE 3/7] Rendering 16:9 Compilations (Vol. {vol_a} & Vol. {vol_b}) ---")
        OUTPUT_COMPS_DIR.mkdir(parents=True, exist_ok=True)
        
        # Vol A
        print(f"\nRendering Volume {vol_a} (Stories 1 to 10)...")
        cmd_comp_a = [
            PYTHON_BIN,
            str(TOOLKIT_DIR / "longform_compilation_runner.py"),
            "--vol", str(vol_a),
            "--start-idx", "0",
            "--count", "10",
            "--stories-file", str(stories_file),
            "--engine", "edge"
        ]
        if force_render:
            cmd_comp_a.append("--force")
        run_cmd(cmd_comp_a, f"Building 16:9 Long-Form Compilation Vol. {vol_a}")

        # Vol B
        print(f"\nRendering Volume {vol_b} (Stories 11 to 20)...")
        cmd_comp_b = [
            PYTHON_BIN,
            str(TOOLKIT_DIR / "longform_compilation_runner.py"),
            "--vol", str(vol_b),
            "--start-idx", "10",
            "--count", "10",
            "--stories-file", str(stories_file),
            "--engine", "edge"
        ]
        if force_render:
            cmd_comp_b.append("--force")
        run_cmd(cmd_comp_b, f"Building 16:9 Long-Form Compilation Vol. {vol_b}")

        # Generate Thumbnails
        print(f"\nGenerating 16:9 Thumbnails for Vol. {vol_a} & Vol. {vol_b}...")
        thumb_a = OUTPUT_COMPS_DIR / f"thumbnail_vol{vol_a}.png"
        thumb_b = OUTPUT_COMPS_DIR / f"thumbnail_vol{vol_b}.png"
        
        with open(stories_file, "r", encoding="utf-8") as f:
            stories_data = json.load(f)
            
        story_a = stories_data[0]
        generate_compilation_thumbnail(
            subreddit=story_a.get("subreddit", "r/AmItheAsshole"),
            title_hook=story_a.get("title", ""),
            duration_badge="15 MIN COMPILATION",
            vol_str=f"VOL. {vol_a} • NO PARTS",
            output_path=str(thumb_a)
        )
        
        story_b = stories_data[10]
        generate_compilation_thumbnail(
            subreddit=story_b.get("subreddit", "r/maliciouscompliance"),
            title_hook=story_b.get("title", ""),
            duration_badge="15 MIN COMPILATION",
            vol_str=f"VOL. {vol_b} • NO PARTS",
            output_path=str(thumb_b)
        )
        print(f"✅ Thumbnails generated: {thumb_a.name}, {thumb_b.name}")
    else:
        print("\n⏩ [PHASE 3/7] Skipping Long-Form Compilations Rendering")

    # PHASE 4: DevTools Daemon
    start_auto_allow_daemon()

    # PHASE 5: YouTube Long-Form Compilations Upload
    if not skip_upload_comps:
        print(f"\n--- [PHASE 5/7] Uploading YouTube Compilations (Vol. {vol_a} & Vol. {vol_b}) ---")
        run_cmd(["node", str(TOOLKIT_DIR / "upload_yt_compilation.js"), str(vol_a)], f"Uploading Compilation Vol. {vol_a} to YouTube")
        run_cmd(["node", str(TOOLKIT_DIR / "upload_yt_compilation.js"), str(vol_b)], f"Uploading Compilation Vol. {vol_b} to YouTube")
    else:
        print("\n⏩ [PHASE 5/7] Skipping YouTube Compilations Upload")

    # PHASE 6: YouTube Shorts Batch Scheduling
    if not skip_sched_yt:
        print(f"\n--- [PHASE 6/7] Scheduling 20 YouTube Shorts ({first_short_id} - {last_short_id}) ---")
        cmd_sched_yt = [
            "node",
            str(TOOLKIT_DIR / "schedule_yt_batch.js"),
            first_short_id,
            last_short_id,
            str(meta_file)
        ]
        run_cmd(cmd_sched_yt, f"Scheduling 20 YouTube Shorts on YouTube Studio (Linked to Vol {vol_a} & Vol {vol_b})")
    else:
        print("\n⏩ [PHASE 6/7] Skipping YouTube Shorts Scheduling")

    # PHASE 7: TikTok Shorts Batch Scheduling
    if not skip_sched_tt:
        print(f"\n--- [PHASE 7/7] Scheduling 20 TikTok Shorts ({first_short_id} - {last_short_id}) ---")
        cmd_sched_tt = [
            "node",
            str(TOOLKIT_DIR / "schedule_tiktok_shorts.js"),
            first_short_id,
            last_short_id,
            str(meta_file)
        ]
        run_cmd(cmd_sched_tt, f"Scheduling 20 TikTok Shorts on TikTok Studio (Full Narrative Captions)")
    else:
        print("\n⏩ [PHASE 7/7] Skipping TikTok Shorts Scheduling")

    total_time = (time.time() - t_start) / 60
    print("\n" + "="*65)
    print(f"🎉 AUTOPILOT RUN FOR BATCH {batch_num} COMPLETED IN {total_time:.1f} MINUTES!")
    print(f"📊 20 Shorts Scheduled on YouTube Studio ({first_short_id} to {last_short_id})")
    print(f"📊 20 Shorts Scheduled on TikTok Studio with full narrative hooks")
    print(f"📊 2 Anchor Compilations Public on YouTube (Vol. {vol_a} & Vol. {vol_b})")
    print("="*65 + "\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Master Content Autopilot for @TiktokPlaysGames")
    parser.add_argument("--batch", type=int, default=3, help="Batch number (e.g. 3)")
    parser.add_argument("--start-date", default="2026-10-11", help="Target calendar start date YYYY-MM-DD (Sunday)")
    parser.add_argument("--force", action="store_true", help="Force re-rendering of existing video files")
    parser.add_argument("--skip-stories", action="store_true", help="Skip story JSON generation")
    parser.add_argument("--skip-render-shorts", action="store_true", help="Skip vertical shorts rendering")
    parser.add_argument("--skip-render-comps", action="store_true", help="Skip longform compilations rendering")
    parser.add_argument("--skip-upload-comps", action="store_true", help="Skip uploading compilations to YouTube")
    parser.add_argument("--skip-sched-yt", action="store_true", help="Skip scheduling shorts on YouTube")
    parser.add_argument("--skip-sched-tt", action="store_true", help="Skip scheduling shorts on TikTok")
    args = parser.parse_args()

    run_autopilot(
        batch_num=args.batch,
        start_date=args.start_date,
        force_render=args.force,
        skip_stories=args.skip_stories,
        skip_render_shorts=args.skip_render_shorts,
        skip_render_comps=args.skip_render_comps,
        skip_upload_comps=args.skip_upload_comps,
        skip_sched_yt=args.skip_sched_yt,
        skip_sched_tt=args.skip_sched_tt
    )
