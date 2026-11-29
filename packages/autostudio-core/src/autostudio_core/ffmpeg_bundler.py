"""Portable static FFmpeg binary packager for macOS (ARM/Intel), Windows (x64), and Linux (x64)."""

from __future__ import annotations

import io
import os
import shutil
import stat
import tarfile
import urllib.request
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class FFmpegArtifactSpec:
    target: str
    url: str
    archive_type: str  # "zip" | "tar.xz"
    binary_name: str
    probe_url: str | None = None


STATIC_BUILD_MANIFEST: dict[str, FFmpegArtifactSpec] = {
    "darwin-arm64": FFmpegArtifactSpec(
        target="darwin-arm64",
        url="https://www.osxexperts.net/ffmpeg7arm.zip",
        probe_url="https://www.osxexperts.net/ffprobe7arm.zip",
        archive_type="zip",
        binary_name="ffmpeg",
    ),
    "darwin-x64": FFmpegArtifactSpec(
        target="darwin-x64",
        url="https://evermeet.cx/ffmpeg/getrelease/zip",
        probe_url="https://evermeet.cx/ffmpeg/getrelease/ffprobe/zip",
        archive_type="zip",
        binary_name="ffmpeg",
    ),
    "win32-x64": FFmpegArtifactSpec(
        target="win32-x64",
        url="https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-win64-gpl.zip",
        archive_type="zip",
        binary_name="ffmpeg.exe",
    ),
    "linux-x64": FFmpegArtifactSpec(
        target="linux-x64",
        url="https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-linux64-gpl.tar.xz",
        archive_type="tar.xz",
        binary_name="ffmpeg",
    ),
}


def default_bin_dir() -> Path:
    return Path(__file__).resolve().parents[2] / "bin"


def bundle_ffmpeg(
    targets: Iterable[str],
    bin_dir: Path | None = None,
    dry_run: bool = False,
) -> list[dict[str, str]]:
    """Download and extract static FFmpeg/FFprobe binaries into bin_dir/<target>/."""
    dest_root = Path(bin_dir) if bin_dir else default_bin_dir()
    results: list[dict[str, str]] = []

    for target in targets:
        if target not in STATIC_BUILD_MANIFEST:
            raise ValueError(f"Unsupported FFmpeg target: {target}. Valid: {list(STATIC_BUILD_MANIFEST)}")
        spec = STATIC_BUILD_MANIFEST[target]
        target_dir = dest_root / target

        if dry_run:
            results.append(
                {
                    "target": target,
                    "status": "dry-run",
                    "url": spec.url,
                    "dest": str(target_dir / spec.binary_name),
                }
            )
            continue

        target_dir.mkdir(parents=True, exist_ok=True)
        _download_and_extract(spec.url, spec.archive_type, target_dir, target)
        if spec.probe_url:
            _download_and_extract(spec.probe_url, spec.archive_type, target_dir, target)

        results.append(
            {
                "target": target,
                "status": "installed",
                "url": spec.url,
                "dest": str(target_dir / spec.binary_name),
            }
        )

    return results


def _download_and_extract(url: str, archive_type: str, target_dir: Path, target: str) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": "AutoStudio-Core/0.1"})
    with urllib.request.urlopen(req, timeout=120) as resp:
        payload = resp.read()

    wanted_names = {"ffmpeg.exe", "ffprobe.exe"} if target.startswith("win32") else {"ffmpeg", "ffprobe"}

    if archive_type == "zip":
        with zipfile.ZipFile(io.BytesIO(payload)) as zf:
            for member in zf.infolist():
                base = Path(member.filename).name
                if base in wanted_names and not member.is_dir():
                    out_path = target_dir / base
                    with zf.open(member) as src, open(out_path, "wb") as dst:
                        shutil.copyfileobj(src, dst)
                    _make_executable(out_path)
    elif archive_type == "tar.xz":
        with tarfile.open(fileobj=io.BytesIO(payload), mode="r:xz") as tf:
            for member in tf.getmembers():
                base = Path(member.name).name
                if base in wanted_names and member.isfile():
                    extracted = tf.extractfile(member)
                    if extracted is not None:
                        out_path = target_dir / base
                        with open(out_path, "wb") as dst:
                            shutil.copyfileobj(extracted, dst)
                        _make_executable(out_path)
    else:
        raise ValueError(f"Unsupported archive type: {archive_type}")


def _make_executable(path: Path) -> None:
    if os.name != "nt":
        mode = path.stat().st_mode
        path.chmod(mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
