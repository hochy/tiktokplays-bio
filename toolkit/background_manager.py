#!/usr/bin/env python3
"""
Background Video Manager for @TiktokPlaysGames
Manages library of vertical (9:16) and horizontal (16:9) gameplay/satisfying backgrounds.
Provides deterministic round-robin and randomized alternation across video batches.
"""

import os
import random
from pathlib import Path
from typing import List, Optional

DEFAULT_VERTICAL_DIR = Path("/home/jeremy/PhoneShare/backgrounds/vertical")
DEFAULT_HORIZONTAL_DIR = Path("/home/jeremy/PhoneShare/backgrounds/horizontal")
FALLBACK_VERTICAL = Path("/home/jeremy/PhoneShare/minecraft_gameplay.mp4")
FALLBACK_HORIZONTAL = Path("/home/jeremy/PhoneShare/gameplay_16x9.mp4")

NAME_MAP = {
    "minecraft": "Minecraft Parkour",
    "subway": "Subway Surfers",
    "gta": "GTA V Mega Ramp",
    "sand": "Kinetic Sand ASMR",
    "soap": "Satisfying Soap ASMR",
    "beamng": "BeamNG Mega Ramp",
    "satisfying": "Satisfying Visuals"
}

def list_backgrounds(orientation: str = "vertical") -> List[Path]:
    """Returns all available background MP4 files for the specified orientation."""
    bg_dir = DEFAULT_VERTICAL_DIR if orientation == "vertical" else DEFAULT_HORIZONTAL_DIR
    if bg_dir.exists():
        files = sorted([f for f in bg_dir.glob("*.mp4") if f.is_file() and f.stat().st_size > 100000])
        if files:
            return files
            
    # Fallback to legacy single file
    fallback = FALLBACK_VERTICAL if orientation == "vertical" else FALLBACK_HORIZONTAL
    if fallback.exists():
        return [fallback]
    return []

def get_background(
    orientation: str = "vertical",
    preferred_type: Optional[str] = None,
    seed_index: Optional[int] = None
) -> Path:
    """
    Selects a background video.
    - If preferred_type is provided, matches by filename keyword.
    - If seed_index is provided, cycles deterministically (round-robin).
    - Otherwise, picks randomly.
    """
    backgrounds = list_backgrounds(orientation)
    if not backgrounds:
        fallback = FALLBACK_VERTICAL if orientation == "vertical" else FALLBACK_HORIZONTAL
        return fallback

    # 1. Match preferred type if requested
    if preferred_type:
        pref = preferred_type.lower()
        matches = [b for b in backgrounds if pref in b.stem.lower()]
        if matches:
            if seed_index is not None:
                return matches[seed_index % len(matches)]
            return random.choice(matches)

    # 2. Round-robin cycle by index
    if seed_index is not None:
        return backgrounds[seed_index % len(backgrounds)]

    # 3. Random choice
    return random.choice(backgrounds)

def get_clean_bg_name(bg_path: Path) -> str:
    """Returns a readable display label for logging & metadata."""
    stem = bg_path.stem.lower()
    for key, label in NAME_MAP.items():
        if key in stem:
            return label
    return bg_path.stem.replace("_", " ").title()

if __name__ == "__main__":
    v_bgs = list_backgrounds("vertical")
    print(f"🎮 Found {len(v_bgs)} Vertical Backgrounds:")
    for b in v_bgs:
        print(f"  - {get_clean_bg_name(b)}: {b}")

    h_bgs = list_backgrounds("horizontal")
    print(f"\n📺 Found {len(h_bgs)} Horizontal Backgrounds:")
    for b in h_bgs:
        print(f"  - {get_clean_bg_name(b)}: {b}")
