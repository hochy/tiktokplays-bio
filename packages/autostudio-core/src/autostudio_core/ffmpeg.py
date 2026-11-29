"""Cross-platform portable FFmpeg/FFprobe binary resolver and verification."""

from __future__ import annotations

import os
import platform
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


@dataclass(frozen=True)
class FFmpegBinaries:
    ffmpeg: Path
    ffprobe: Optional[Path]
    source: str


def detect_platform_tag(system: Optional[str] = None, machine: Optional[str] = None) -> str:
    """Return canonical platform tag: darwin-arm64, darwin-x64, win32-x64, or linux-x64."""
    sys_name = (system or platform.system()).lower()
    arch = (machine or platform.machine()).lower()

    if sys_name == "darwin":
        return "darwin-arm64" if arch in ("arm64", "aarch64") else "darwin-x64"
    if sys_name in ("windows", "win32"):
        return "win32-x64"
    if arch in ("arm64", "aarch64"):
        return "linux-arm64"
    return "linux-x64"


def resolve_ffmpeg(
    configured_ffmpeg: Optional[Path] = None,
    configured_ffprobe: Optional[Path] = None,
    bin_dir: Optional[Path] = None,
) -> FFmpegBinaries:
    """
    Resolve ffmpeg and ffprobe in priority order:
    1. Explicit configured_ffmpeg path
    2. AUTOSTUDIO_FFMPEG_PATH environment variable
    3. Bundled binary in bin_dir/<platform-tag>/ffmpeg(.exe)
    4. System PATH via shutil.which
    """
    exe_suffix = ".exe" if detect_platform_tag().startswith("win32") else ""

    if configured_ffmpeg and Path(configured_ffmpeg).is_file():
        probe = configured_ffprobe if (configured_ffprobe and Path(configured_ffprobe).is_file()) else None
        if not probe:
            sibling = Path(configured_ffmpeg).with_name(f"ffprobe{exe_suffix}")
            probe = sibling if sibling.is_file() else _which_path("ffprobe")
        return FFmpegBinaries(ffmpeg=Path(configured_ffmpeg), ffprobe=probe, source="config")

    env_ffmpeg = os.environ.get("AUTOSTUDIO_FFMPEG_PATH")
    if env_ffmpeg and Path(env_ffmpeg).is_file():
        env_probe = os.environ.get("AUTOSTUDIO_FFPROBE_PATH")
        probe = Path(env_probe) if (env_probe and Path(env_probe).is_file()) else _which_path("ffprobe")
        return FFmpegBinaries(ffmpeg=Path(env_ffmpeg), ffprobe=probe, source="env")

    search_roots = []
    if bin_dir:
        search_roots.append(Path(bin_dir))
    package_bin = Path(__file__).resolve().parents[2] / "bin"
    search_roots.append(package_bin)

    tag = detect_platform_tag()
    for root in search_roots:
        bundled_ffmpeg = root / tag / f"ffmpeg{exe_suffix}"
        if bundled_ffmpeg.is_file():
            bundled_probe = root / tag / f"ffprobe{exe_suffix}"
            return FFmpegBinaries(
                ffmpeg=bundled_ffmpeg,
                ffprobe=bundled_probe if bundled_probe.is_file() else _which_path("ffprobe"),
                source=f"bundled:{tag}",
            )

    sys_ffmpeg = _which_path("ffmpeg")
    if sys_ffmpeg:
        return FFmpegBinaries(ffmpeg=sys_ffmpeg, ffprobe=_which_path("ffprobe"), source="system")

    raise FileNotFoundError(
        "FFmpeg binary not found. Run `autostudio ffmpeg bundle` or install ffmpeg on PATH."
    )


def _which_path(name: str) -> Optional[Path]:
    found = shutil.which(name)
    return Path(found) if found else None


def check_ffmpeg_capabilities(ffmpeg_path: Path) -> dict[str, object]:
    """Verify ffmpeg version and required encoders/filters (libx264, ass/libass)."""
    ver = subprocess.run(
        [str(ffmpeg_path), "-version"],
        capture_output=True,
        text=True,
        check=True,
    )
    first_line = ver.stdout.splitlines()[0] if ver.stdout else ""

    encoders = subprocess.run(
        [str(ffmpeg_path), "-encoders"],
        capture_output=True,
        text=True,
        check=True,
    )
    filters = subprocess.run(
        [str(ffmpeg_path), "-filters"],
        capture_output=True,
        text=True,
        check=True,
    )

    return {
        "version": first_line,
        "has_libx264": "libx264" in encoders.stdout,
        "has_aac": "aac" in encoders.stdout,
        "has_ass_filter": " ass " in filters.stdout or "subtitles" in filters.stdout,
    }
