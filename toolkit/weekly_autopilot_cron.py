#!/usr/bin/env python3
"""
Weekly Cron Trigger for @TiktokPlaysGames Master Autopilot
Automatically runs every Thursday evening to prepare and schedule the entire upcoming week.
Calculates upcoming Sunday date and batch number dynamically from anchor base (2026-09-27).
"""

import sys
import time
import datetime
import subprocess
from pathlib import Path

TOOLKIT_DIR = Path(__file__).parent.resolve()
BASE_ANCHOR_SUNDAY = datetime.date(2026, 9, 27) # Batch 1 Start
LOG_FILE = Path("/home/jeremy/PhoneShare/autopilot_cron.log")

def get_target_batch_info():
    today = datetime.date.today()
    # Days until next Sunday (weekday 6)
    days_ahead = (6 - today.weekday()) % 7
    if days_ahead == 0:
        days_ahead = 7
    next_sunday = today + datetime.timedelta(days=days_ahead)
    batch_num = ((next_sunday - BASE_ANCHOR_SUNDAY).days // 7) + 1
    return batch_num, next_sunday

def run_weekly_autopilot(dry_run: bool = False):
    batch_num, next_sunday = get_target_batch_info()
    start_date_str = next_sunday.isoformat()
    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_header = f"""
=================================================================
🕒 WEEKLY AUTOPILOT CRON TRIGGER: {now_str}
📅 Target Sunday: {start_date_str}
📦 Target Batch: Batch {batch_num} (Stories {(batch_num - 1) * 20 + 1} to {batch_num * 20})
=================================================================
"""
    print(log_header)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(log_header)

    venv_py = TOOLKIT_DIR / "venv" / "bin" / "python3"
    python_bin = str(venv_py) if venv_py.exists() else sys.executable

    cmd = [
        python_bin,
        str(TOOLKIT_DIR / "autopilot.py"),
        "--batch", str(batch_num),
        "--start-date", start_date_str
    ]

    if dry_run:
        print("Dry run requested. Command to execute:", " ".join(cmd))
        return 0

    t0 = time.time()
    try:
        proc = subprocess.run(cmd, check=True)
        elapsed = (time.time() - t0) / 60
        success_msg = f"✅ Weekly Autopilot for Batch {batch_num} finished successfully in {elapsed:.1f} minutes.\n"
        print(success_msg)
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(success_msg)
        return proc.returncode
    except subprocess.CalledProcessError as e:
        err_msg = f"❌ Weekly Autopilot for Batch {batch_num} failed with returncode {e.returncode}.\n"
        print(err_msg, file=sys.stderr)
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(err_msg)
        return e.returncode

if __name__ == "__main__":
    is_dry = "--dry-run" in sys.argv
    ret = run_weekly_autopilot(dry_run=is_dry)
    sys.exit(ret)
