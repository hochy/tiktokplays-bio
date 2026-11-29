"""Tests for autostudio-core Phase 1 modules and CLI."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from click.testing import CliRunner

from autostudio_core.backgrounds import clean_background_name, select_background
from autostudio_core.cli import main
from autostudio_core.config import (
    AppConfig,
    ChannelConfig,
    load_app_config,
    load_channel_config,
    save_app_config,
    save_channel_config,
)
from autostudio_core.distributor import schedule_media
from autostudio_core.ffmpeg import check_ffmpeg_capabilities, detect_platform_tag, resolve_ffmpeg
from autostudio_core.ffmpeg_bundler import bundle_ffmpeg
from autostudio_core.stories import check_crp_duration, normalize_spoken_text
from autostudio_core.subtitles import vtt_to_ass, words_to_ass
from autostudio_core.visuals import generate_reddit_card


def test_config_roundtrip_and_validation(tmp_path: Path) -> None:
    app_cfg = AppConfig()
    cfg_path = save_app_config(app_cfg, tmp_path / "config.yaml")
    loaded_app = load_app_config(cfg_path)
    assert loaded_app.chrome.cdp_url == "http://127.0.0.1:9222"

    chan_cfg = ChannelConfig(
        id="tiktok_main",
        handle="tiktokplaygames",
        platform="tiktok",
        expected_account="tiktokplaygames",
    )
    chan_path = save_channel_config(chan_cfg, tmp_path / "channel.json")
    loaded_chan = load_channel_config(chan_path)
    assert loaded_chan.expected_account == "tiktokplaygames"

    with pytest.raises(ValueError):
        ChannelConfig(
            id="bad",
            handle="bad",
            expected_account="bad",
            schedule={"default_times": ["25:99"]},
        )


def test_ffmpeg_platform_tags_and_bundled_resolution(tmp_path: Path) -> None:
    assert detect_platform_tag("Darwin", "arm64") == "darwin-arm64"
    assert detect_platform_tag("Darwin", "x86_64") == "darwin-x64"
    assert detect_platform_tag("Windows", "AMD64") == "win32-x64"
    assert detect_platform_tag("Linux", "x86_64") == "linux-x64"

    # Bundled resolution priority
    tag = detect_platform_tag()
    exe_suffix = ".exe" if tag.startswith("win32") else ""
    bundled_dir = tmp_path / "bin" / tag
    bundled_dir.mkdir(parents=True)
    fake_ffmpeg = bundled_dir / f"ffmpeg{exe_suffix}"
    fake_ffmpeg.write_text("stub", encoding="utf-8")

    resolved = resolve_ffmpeg(bin_dir=tmp_path / "bin")
    assert resolved.ffmpeg == fake_ffmpeg
    assert resolved.source == f"bundled:{tag}"

    # System fallback + real capabilities
    sys_bins = resolve_ffmpeg()
    caps = check_ffmpeg_capabilities(sys_bins.ffmpeg)
    assert caps["has_libx264"] is True
    assert caps["has_aac"] is True


def test_ffmpeg_bundler_dry_run(tmp_path: Path) -> None:
    res = bundle_ffmpeg(["darwin-arm64", "darwin-x64", "win32-x64"], bin_dir=tmp_path, dry_run=True)
    assert len(res) == 3
    assert [r["target"] for r in res] == ["darwin-arm64", "darwin-x64", "win32-x64"]
    assert all(r["status"] == "dry-run" for r in res)


def test_subtitles_vtt_and_words_to_ass(tmp_path: Path) -> None:
    vtt_file = tmp_path / "sample.vtt"
    vtt_file.write_text(
        "WEBVTT\n\n00:00:00.000 --> 00:00:03.000\nThis is a six word test\n",
        encoding="utf-8",
    )
    ass_file = tmp_path / "sample.ass"
    count = vtt_to_ass(vtt_file, ass_file, style_key="yellow", chunk_size=3)
    assert count == 2
    content = ass_file.read_text(encoding="utf-8")
    assert "PlayResX: 1080" in content
    assert "THIS IS A" in content
    assert "SIX WORD TEST" in content

    ass_words = tmp_path / "words.ass"
    wcount = words_to_ass([("hello", 0.0, 0.5), ("world", 0.5, 1.0)], ass_words, chunk_size=2)
    assert wcount == 1
    assert "HELLO WORLD" in ass_words.read_text(encoding="utf-8")


def test_stories_normalization_and_crp() -> None:
    normalized = normalize_spoken_text("TIFU by texting my SO and MIL about OP.")
    assert "Today I messed up" in normalized
    assert "partner" in normalized
    assert "mother-in-law" in normalized
    assert "the original poster" in normalized

    assert check_crp_duration(62.5)["passed"] is True
    assert check_crp_duration(45.0)["passed"] is False


def test_generate_reddit_card(tmp_path: Path) -> None:
    out = tmp_path / "card.png"
    saved = generate_reddit_card(
        title="TIFU by testing the automated card generator",
        output_path=out,
        subreddit="r/tifu",
        author="u/Tester",
    )
    assert saved.is_file()
    assert saved.stat().st_size > 1000


def test_background_selection(tmp_path: Path) -> None:
    vdir = tmp_path / "vertical"
    vdir.mkdir()
    mc = vdir / "minecraft_parkour_01.mp4"
    gta = vdir / "gta_ramp_01.mp4"
    mc.write_bytes(b"x" * 150_000)
    gta.write_bytes(b"x" * 150_000)

    picked = select_background("vertical", preferred_type="gta", vertical_dir=vdir)
    assert picked == gta
    assert clean_background_name(mc) == "Minecraft Parkour"


def test_distributor_dry_run(tmp_path: Path) -> None:
    media = tmp_path / "video.mp4"
    media.write_bytes(b"fake-mp4")
    res = schedule_media(
        file_path=media,
        platform="tiktok",
        expected_account="tiktokplaygames",
        dry_run=True,
    )
    assert res["status"] == "dry-run"
    assert res["expectedAccount"] == "tiktokplaygames"


def test_cli_workflow(tmp_path: Path) -> None:
    runner = CliRunner()
    init_res = runner.invoke(main, ["init", "--dir", str(tmp_path), "--handle", "demo_chan"])
    assert init_res.exit_code == 0

    cfg_path = tmp_path / "config.yaml"
    chan_path = tmp_path / "channel.json"
    val_res = runner.invoke(main, ["validate", "--config", str(cfg_path), "--channel", str(chan_path)])
    assert val_res.exit_code == 0
    assert json.loads(val_res.output)["config"] == "valid"

    bundle_res = runner.invoke(main, ["ffmpeg", "bundle", "--dry-run"])
    assert bundle_res.exit_code == 0
    assert len(json.loads(bundle_res.output)) == 3

    media = tmp_path / "clip.mp4"
    media.write_bytes(b"fake")
    sched_res = runner.invoke(
        main,
        [
            "schedule",
            "--file",
            str(media),
            "--config",
            str(cfg_path),
            "--channel",
            str(chan_path),
            "--dry-run",
        ],
    )
    assert sched_res.exit_code == 0
    assert json.loads(sched_res.output)["status"] == "dry-run"
