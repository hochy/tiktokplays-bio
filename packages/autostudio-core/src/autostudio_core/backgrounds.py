"""Background video selection manager for vertical (9:16) and horizontal (16:9) media."""

from __future__ import annotations

import random
from pathlib import Path
from typing import Optional

NAME_MAP = {
    "minecraft": "Minecraft Parkour",
    "subway": "Subway Surfers",
    "gta": "GTA V Mega Ramp",
    "sand": "Kinetic Sand ASMR",
    "soap": "Satisfying Soap ASMR",
    "beamng": "BeamNG Mega Ramp",
    "satisfying": "Satisfying Visuals",
}


def list_backgrounds(
    orientation: str = "vertical",
    vertical_dir: Optional[Path] = None,
    horizontal_dir: Optional[Path] = None,
    fallback_vertical: Optional[Path] = None,
    fallback_horizontal: Optional[Path] = None,
    min_bytes: int = 100_000,
) -> list[Path]:
    """Return available background MP4 files for the requested orientation."""
    bg_dir = vertical_dir if orientation == "vertical" else horizontal_dir
    if bg_dir and Path(bg_dir).exists():
        files = sorted(
            f for f in Path(bg_dir).glob("*.mp4") if f.is_file() and f.stat().st_size > min_bytes
        )
        if files:
            return files

    fallback = fallback_vertical if orientation == "vertical" else fallback_horizontal
    if fallback and Path(fallback).exists():
        return [Path(fallback)]
    return []


def select_background(
    orientation: str = "vertical",
    preferred_type: Optional[str] = None,
    seed_index: Optional[int] = None,
    vertical_dir: Optional[Path] = None,
    horizontal_dir: Optional[Path] = None,
    fallback_vertical: Optional[Path] = None,
    fallback_horizontal: Optional[Path] = None,
) -> Optional[Path]:
    """Select a background video by keyword preference, round-robin index, or random choice."""
    backgrounds = list_backgrounds(
        orientation=orientation,
        vertical_dir=vertical_dir,
        horizontal_dir=horizontal_dir,
        fallback_vertical=fallback_vertical,
        fallback_horizontal=fallback_horizontal,
    )
    if not backgrounds:
        return None

    if preferred_type:
        pref = preferred_type.lower()
        matches = [b for b in backgrounds if pref in b.stem.lower()]
        if matches:
            return matches[seed_index % len(matches)] if seed_index is not None else random.choice(matches)

    if seed_index is not None:
        return backgrounds[seed_index % len(backgrounds)]

    return random.choice(backgrounds)


def clean_background_name(bg_path: Path) -> str:
    """Return human-readable display label for a background video."""
    stem = bg_path.stem.lower()
    for key, label in NAME_MAP.items():
        if key in stem:
            return label
    return bg_path.stem.replace("_", " ").title()
