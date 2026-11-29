"""Standardized configuration schemas for config.yaml and channel.json."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Literal, Optional

import yaml
from pydantic import BaseModel, Field, field_validator

ContentFormat = Literal[
    "reddit_short",
    "longform",
    "email_drama",
    "photo_carousel",
    "text_song",
]
Platform = Literal["tiktok", "youtube"]
CaptionStyle = Literal["white_shadow", "yellow", "green", "box"]
TTSProvider = Literal["edge_tts", "elevenlabs"]


class PathsConfig(BaseModel):
    output_dir: Path = Field(default=Path("./output"))
    cache_dir: Path = Field(default=Path("./.autostudio_cache"))
    vertical_backgrounds_dir: Optional[Path] = Field(default=None)
    horizontal_backgrounds_dir: Optional[Path] = Field(default=None)
    fallback_vertical_bg: Optional[Path] = Field(default=None)
    fallback_horizontal_bg: Optional[Path] = Field(default=None)


class FFmpegConfig(BaseModel):
    ffmpeg_path: Optional[Path] = Field(default=None)
    ffprobe_path: Optional[Path] = Field(default=None)
    bin_dir: Optional[Path] = Field(default=None)
    video_preset: str = Field(default="medium")
    crf: int = Field(default=20, ge=0, le=51)
    fps: int = Field(default=60, ge=24, le=120)


class ChromeConfig(BaseModel):
    cdp_url: str = Field(default="http://127.0.0.1:9222")
    selectors_url: Optional[str] = Field(default=None)
    selectors_path: Optional[Path] = Field(default=None)


class TTSConfig(BaseModel):
    provider: TTSProvider = Field(default="edge_tts")
    voice: str = Field(default="en-US-BrianNeural")
    rate: str = Field(default="+5%")
    elevenlabs_voice_id: str = Field(default="pNInz6obpgDQGcFmaJgB")


class AppConfig(BaseModel):
    """Global application configuration (config.yaml)."""

    version: str = Field(default="1.0")
    paths: PathsConfig = Field(default_factory=PathsConfig)
    ffmpeg: FFmpegConfig = Field(default_factory=FFmpegConfig)
    chrome: ChromeConfig = Field(default_factory=ChromeConfig)
    tts: TTSConfig = Field(default_factory=TTSConfig)


class BrandingConfig(BaseModel):
    bumper_path: Optional[Path] = Field(default=None)
    watermark_text: Optional[str] = Field(default=None)
    cta_text: str = Field(default="Follow for part two")
    default_hashtags: list[str] = Field(default_factory=lambda: ["#storytime", "#redditstories"])


class ScheduleConfig(BaseModel):
    timezone: str = Field(default="America/Chicago")
    default_times: list[str] = Field(default_factory=lambda: ["09:00", "13:00", "17:00", "21:00"])
    min_duration_seconds: int = Field(default=61, ge=1)

    @field_validator("default_times")
    @classmethod
    def validate_times(cls, v: list[str]) -> list[str]:
        for t in v:
            parts = t.split(":")
            if len(parts) != 2 or not (parts[0].isdigit() and parts[1].isdigit()):
                raise ValueError(f"Invalid HH:MM schedule time: {t}")
            hh, mm = int(parts[0]), int(parts[1])
            if not (0 <= hh <= 23 and 0 <= mm <= 59):
                raise ValueError(f"Out of range schedule time: {t}")
        return v


class ChannelConfig(BaseModel):
    """Per-channel configuration (channel.json)."""

    id: str = Field(min_length=1)
    handle: str = Field(min_length=1)
    platform: Platform = Field(default="tiktok")
    expected_account: str = Field(min_length=1, description="Username verified via /passport/web/account/info/")
    format: ContentFormat = Field(default="reddit_short")
    caption_style: CaptionStyle = Field(default="white_shadow")
    tts: TTSConfig = Field(default_factory=TTSConfig)
    branding: BrandingConfig = Field(default_factory=BrandingConfig)
    schedule: ScheduleConfig = Field(default_factory=ScheduleConfig)


def load_app_config(path: str | Path) -> AppConfig:
    """Load and validate config.yaml."""
    p = Path(path)
    data = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    return AppConfig.model_validate(data)


def save_app_config(config: AppConfig, path: str | Path) -> Path:
    """Serialize AppConfig to config.yaml."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    data = config.model_dump(mode="json")
    p.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return p


def load_channel_config(path: str | Path) -> ChannelConfig:
    """Load and validate channel.json."""
    p = Path(path)
    data = json.loads(p.read_text(encoding="utf-8"))
    return ChannelConfig.model_validate(data)


def save_channel_config(config: ChannelConfig, path: str | Path) -> Path:
    """Serialize ChannelConfig to channel.json."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(config.model_dump_json(indent=2) + "\n", encoding="utf-8")
    return p
