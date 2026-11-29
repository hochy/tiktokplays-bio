"""Python wrapper for the Node.js CDP distribution driver."""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path
from typing import Optional


def _scheduler_script_path() -> Path:
    return Path(__file__).resolve().parents[2] / "dist_cdp" / "scheduler.js"


def _default_selectors_path() -> Path:
    return Path(__file__).resolve().parent / "selectors.json"


def schedule_media(
    file_path: str | Path,
    platform: str = "tiktok",
    cdp_url: str = "http://127.0.0.1:9222",
    expected_account: Optional[str] = None,
    caption: Optional[str] = None,
    selectors_path: Optional[Path] = None,
    dry_run: bool = False,
) -> dict[str, object]:
    """Invoke the Node.js CDP scheduler and return its structured JSON result."""
    node_bin = shutil.which("node")
    if not node_bin:
        raise FileNotFoundError("Node.js binary ('node') not found on PATH")

    script = _scheduler_script_path()
    selectors = selectors_path if selectors_path else _default_selectors_path()

    cmd = [
        node_bin,
        str(script),
        "--platform",
        platform,
        "--file",
        str(file_path),
        "--cdp-url",
        cdp_url,
        "--selectors",
        str(selectors),
    ]
    if expected_account:
        cmd.extend(["--expected-account", expected_account])
    if caption:
        cmd.extend(["--caption", caption])
    if dry_run:
        cmd.append("--dry-run")

    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    last_line = res.stdout.strip().splitlines()[-1]
    return json.loads(last_line)
