"""Story schema, spoken text normalization, and CRP compliance helpers."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Optional

from pydantic import BaseModel, Field

ACRONYM_MAP_CASE_SENSITIVE = {
    r"\bSO\b": "partner",
    r"\bS/O\b": "partner",
    r"\bS\.O\.\b": "partner",
    r"\bOP\b": "the original poster",
}

ACRONYM_MAP_CASE_INSENSITIVE = {
    r"\bTIFU\b": "Today I messed up",
    r"\bAITA\b": "Am I the jerk",
    r"\bWIBTA\b": "Would I be the bad guy",
    r"\bAIO\b": "Am I overreacting",
    r"\bTL;?DR\b": "Too long didn't read",
    r"\bMIL\b": "mother-in-law",
    r"\bFIL\b": "father-in-law",
    r"\bSIL\b": "sister-in-law",
    r"\bBIL\b": "brother-in-law",
}


class StoryItem(BaseModel):
    """Standardized story/script payload for video generation."""

    id: str = Field(min_length=1)
    title: str = Field(min_length=1)
    body: str = Field(min_length=1)
    subreddit: str = Field(default="r/tifu")
    author: str = Field(default="u/Storyteller")
    time_str: str = Field(default="6 hr. ago")
    upvotes: str = Field(default="18.2k")
    comments: str = Field(default="1.1k")
    tiktok_caption: Optional[str] = Field(default=None)
    preferred_bg: Optional[str] = Field(default=None)
    voice: Optional[str] = Field(default=None)
    rate: Optional[str] = Field(default=None)


def normalize_spoken_text(text: str) -> str:
    """Replace Reddit acronyms with natural spoken English for TTS and subtitles."""
    for pattern, replacement in ACRONYM_MAP_CASE_SENSITIVE.items():
        text = re.sub(pattern, replacement, text)
    for pattern, replacement in ACRONYM_MAP_CASE_INSENSITIVE.items():
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    return text


def check_crp_duration(duration_seconds: float, min_seconds: float = 61.0) -> dict[str, object]:
    """Verify video duration meets TikTok Creator Rewards Program (>60s) threshold."""
    passed = duration_seconds >= min_seconds
    return {
        "passed": passed,
        "duration_seconds": round(duration_seconds, 2),
        "min_seconds": min_seconds,
    }


def load_story(path: str | Path) -> StoryItem:
    """Load a StoryItem from a JSON file."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return StoryItem.model_validate(data)
