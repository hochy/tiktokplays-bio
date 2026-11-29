"""Unified CLI entrypoint for AutoStudio Core (`autostudio`)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

import click

from autostudio_core.audio import synthesize_voiceover
from autostudio_core.backgrounds import select_background
from autostudio_core.config import (
    AppConfig,
    ChannelConfig,
    load_app_config,
    load_channel_config,
    save_app_config,
    save_channel_config,
)
from autostudio_core.distributor import schedule_media
from autostudio_core.ffmpeg import check_ffmpeg_capabilities, resolve_ffmpeg
from autostudio_core.ffmpeg_bundler import STATIC_BUILD_MANIFEST, bundle_ffmpeg
from autostudio_core.renderer import render_video
from autostudio_core.stories import check_crp_duration, load_story, normalize_spoken_text
from autostudio_core.subtitles import vtt_to_ass
from autostudio_core.visuals import generate_reddit_card


@click.group()
@click.version_option(package_name="autostudio-core")
def main() -> None:
    """AutoStudio AI Core Engine CLI."""


@main.command()
@click.option("--dir", "target_dir", type=click.Path(path_type=Path), default=Path("."))
@click.option("--handle", default="tiktokplaygames", help="Primary channel handle.")
@click.option("--platform", type=click.Choice(["tiktok", "youtube"]), default="tiktok")
def init(target_dir: Path, handle: str, platform: str) -> None:
    """Scaffold standardized config.yaml and channel.json files."""
    target_dir.mkdir(parents=True, exist_ok=True)
    app_cfg = AppConfig()
    chan_cfg = ChannelConfig(
        id=f"{platform}_{handle}",
        handle=handle,
        platform=platform,
        expected_account=handle,
    )
    cfg_path = save_app_config(app_cfg, target_dir / "config.yaml")
    chan_path = save_channel_config(chan_cfg, target_dir / "channel.json")
    click.echo(f"Created {cfg_path}")
    click.echo(f"Created {chan_path}")


@main.command()
@click.option("--config", "config_path", type=click.Path(exists=True, path_type=Path), required=True)
@click.option("--channel", "channel_path", type=click.Path(exists=True, path_type=Path), required=False)
def validate(config_path: Path, channel_path: Optional[Path]) -> None:
    """Validate config.yaml, optional channel.json, and FFmpeg capabilities."""
    app_cfg = load_app_config(config_path)
    bins = resolve_ffmpeg(
        configured_ffmpeg=app_cfg.ffmpeg.ffmpeg_path,
        configured_ffprobe=app_cfg.ffmpeg.ffprobe_path,
        bin_dir=app_cfg.ffmpeg.bin_dir,
    )
    caps = check_ffmpeg_capabilities(bins.ffmpeg)
    result: dict[str, object] = {
        "config": "valid",
        "ffmpeg": str(bins.ffmpeg),
        "ffmpeg_source": bins.source,
        "capabilities": caps,
    }
    if channel_path:
        chan_cfg = load_channel_config(channel_path)
        result["channel"] = chan_cfg.id
    click.echo(json.dumps(result, indent=2))


@main.group()
def ffmpeg() -> None:
    """Manage portable static FFmpeg binaries."""


@ffmpeg.command("check")
@click.option("--config", "config_path", type=click.Path(exists=True, path_type=Path), required=False)
def ffmpeg_check(config_path: Optional[Path]) -> None:
    """Check resolved FFmpeg/FFprobe binary paths and codecs."""
    app_cfg = load_app_config(config_path) if config_path else AppConfig()
    bins = resolve_ffmpeg(
        configured_ffmpeg=app_cfg.ffmpeg.ffmpeg_path,
        configured_ffprobe=app_cfg.ffmpeg.ffprobe_path,
        bin_dir=app_cfg.ffmpeg.bin_dir,
    )
    caps = check_ffmpeg_capabilities(bins.ffmpeg)
    click.echo(
        json.dumps(
            {
                "ffmpeg": str(bins.ffmpeg),
                "ffprobe": str(bins.ffprobe) if bins.ffprobe else None,
                "source": bins.source,
                "capabilities": caps,
            },
            indent=2,
        )
    )


@ffmpeg.command("bundle")
@click.option(
    "--target",
    "targets",
    multiple=True,
    type=click.Choice([*STATIC_BUILD_MANIFEST.keys(), "all"]),
    default=["darwin-arm64", "darwin-x64", "win32-x64"],
    help="Target platforms to package static FFmpeg binaries for.",
)
@click.option("--bin-dir", type=click.Path(path_type=Path), default=None)
@click.option("--dry-run", is_flag=True, help="Print planned downloads without downloading.")
def ffmpeg_bundle(targets: tuple[str, ...], bin_dir: Optional[Path], dry_run: bool) -> None:
    """Download and package static FFmpeg binaries for macOS (ARM/Intel) and Windows (x64)."""
    resolved = list(STATIC_BUILD_MANIFEST.keys()) if "all" in targets else list(targets)
    res = bundle_ffmpeg(resolved, bin_dir=bin_dir, dry_run=dry_run)
    click.echo(json.dumps(res, indent=2))


@main.command()
@click.option("--text", required=True, help="Narration text to synthesize.")
@click.option("--out-dir", type=click.Path(path_type=Path), required=True)
@click.option("--stem", default="voiceover")
@click.option("--provider", type=click.Choice(["edge_tts", "elevenlabs"]), default="edge_tts")
@click.option("--voice", default="en-US-BrianNeural")
@click.option("--rate", default="+5%")
def audio(text: str, out_dir: Path, stem: str, provider: str, voice: str, rate: str) -> None:
    """Synthesize voiceover audio and subtitle timestamps."""
    bins = resolve_ffmpeg()
    res = synthesize_voiceover(
        text=normalize_spoken_text(text),
        output_dir=out_dir,
        stem=stem,
        provider=provider,
        voice=voice,
        rate=rate,
        binaries=bins,
    )
    click.echo(
        json.dumps(
            {
                "audio_path": str(res.audio_path),
                "vtt_path": str(res.vtt_path) if res.vtt_path else None,
                "align_path": str(res.align_path) if res.align_path else None,
                "duration_seconds": res.duration_seconds,
            },
            indent=2,
        )
    )


@main.command()
@click.option("--vtt", "vtt_path", type=click.Path(exists=True, path_type=Path), required=True)
@click.option("--ass", "ass_path", type=click.Path(path_type=Path), required=True)
@click.option("--style", default="white_shadow")
@click.option("--orientation", type=click.Choice(["vertical", "horizontal"]), default="vertical")
@click.option("--cta", default=None)
def subtitles(vtt_path: Path, ass_path: Path, style: str, orientation: str, cta: Optional[str]) -> None:
    """Convert VTT subtitles into chunked, styled ASS captions."""
    count = vtt_to_ass(vtt_path, ass_path, style_key=style, orientation=orientation, cta_text=cta)
    click.echo(json.dumps({"ass_path": str(ass_path), "dialogue_lines": count}, indent=2))


@main.command()
@click.option("--title", required=True)
@click.option("--out", "out_path", type=click.Path(path_type=Path), required=True)
@click.option("--subreddit", default="r/tifu")
@click.option("--author", default="u/Storyteller")
@click.option("--upvotes", default="24.8k")
@click.option("--comments", default="1.4k")
def card(title: str, out_path: Path, subreddit: str, author: str, upvotes: str, comments: str) -> None:
    """Generate a dark-mode Reddit post card PNG."""
    saved = generate_reddit_card(
        title=title,
        output_path=out_path,
        subreddit=subreddit,
        author=author,
        upvotes=upvotes,
        comments=comments,
    )
    click.echo(json.dumps({"card_path": str(saved)}, indent=2))


@main.command()
@click.option("--story", "story_path", type=click.Path(exists=True, path_type=Path), required=True)
@click.option("--config", "config_path", type=click.Path(exists=True, path_type=Path), required=True)
@click.option("--channel", "channel_path", type=click.Path(exists=True, path_type=Path), required=True)
@click.option("--background", "bg_path", type=click.Path(exists=True, path_type=Path), required=False)
def render(story_path: Path, config_path: Path, channel_path: Path, bg_path: Optional[Path]) -> None:
    """End-to-end render: story JSON -> voiceover -> ASS -> card -> MP4."""
    app_cfg = load_app_config(config_path)
    chan_cfg = load_channel_config(channel_path)
    story = load_story(story_path)
    bins = resolve_ffmpeg(
        configured_ffmpeg=app_cfg.ffmpeg.ffmpeg_path,
        configured_ffprobe=app_cfg.ffmpeg.ffprobe_path,
        bin_dir=app_cfg.ffmpeg.bin_dir,
    )

    orientation = "horizontal" if chan_cfg.format == "longform" else "vertical"
    chosen_bg = bg_path or select_background(
        orientation=orientation,
        preferred_type=story.preferred_bg,
        vertical_dir=app_cfg.paths.vertical_backgrounds_dir,
        horizontal_dir=app_cfg.paths.horizontal_backgrounds_dir,
        fallback_vertical=app_cfg.paths.fallback_vertical_bg,
        fallback_horizontal=app_cfg.paths.fallback_horizontal_bg,
    )
    if not chosen_bg:
        raise click.ClickException("No background video found. Provide --background or configure paths.")

    work_dir = app_cfg.paths.output_dir / story.id
    spoken = normalize_spoken_text(f"{story.title}. {story.body}")
    audio_res = synthesize_voiceover(
        text=spoken,
        output_dir=work_dir,
        stem=story.id,
        provider=chan_cfg.tts.provider,
        voice=story.voice or chan_cfg.tts.voice,
        rate=story.rate or chan_cfg.tts.rate,
        elevenlabs_voice_id=chan_cfg.tts.elevenlabs_voice_id,
        binaries=bins,
    )
    if not audio_res.vtt_path:
        raise click.ClickException("VTT output required for render pipeline.")

    ass_path = work_dir / f"{story.id}.ass"
    vtt_to_ass(
        audio_res.vtt_path,
        ass_path,
        style_key=chan_cfg.caption_style,
        orientation=orientation,
        cta_text=chan_cfg.branding.cta_text if orientation == "vertical" else None,
    )

    card_path = None
    if chan_cfg.format == "reddit_short":
        card_path = generate_reddit_card(
            title=story.title,
            output_path=work_dir / f"{story.id}_card.png",
            subreddit=story.subreddit,
            author=story.author,
            time_str=story.time_str,
            upvotes=story.upvotes,
            comments=story.comments,
        )

    out_mp4 = work_dir / f"{story.id}.mp4"
    render_video(
        background_path=chosen_bg,
        audio_path=audio_res.audio_path,
        ass_path=ass_path,
        output_path=out_mp4,
        binaries=bins,
        orientation=orientation,
        card_image_path=card_path,
        preset=app_cfg.ffmpeg.video_preset,
        crf=app_cfg.ffmpeg.crf,
        fps=app_cfg.ffmpeg.fps,
    )
    crp = check_crp_duration(audio_res.duration_seconds, chan_cfg.schedule.min_duration_seconds)
    click.echo(json.dumps({"output_mp4": str(out_mp4), "crp_compliance": crp}, indent=2))


@main.command()
@click.option("--file", "file_path", type=click.Path(exists=True, path_type=Path), required=True)
@click.option("--config", "config_path", type=click.Path(exists=True, path_type=Path), required=True)
@click.option("--channel", "channel_path", type=click.Path(exists=True, path_type=Path), required=True)
@click.option("--caption", default="")
@click.option("--dry-run", is_flag=True)
def schedule(
    file_path: Path,
    config_path: Path,
    channel_path: Path,
    caption: str,
    dry_run: bool,
) -> None:
    """Schedule a rendered video via Chrome DevTools Protocol with account isolation."""
    app_cfg = load_app_config(config_path)
    chan_cfg = load_channel_config(channel_path)
    res = schedule_media(
        file_path=file_path,
        platform=chan_cfg.platform,
        cdp_url=app_cfg.chrome.cdp_url,
        expected_account=chan_cfg.expected_account,
        caption=caption,
        selectors_path=app_cfg.chrome.selectors_path,
        dry_run=dry_run,
    )
    click.echo(json.dumps(res, indent=2))


@main.command("web")
@click.option("--host", default="127.0.0.1", help="Bind host (use 0.0.0.0 for LAN/mobile access).")
@click.option("--port", default=8080, type=int, help="HTTP port.")
@click.option("--output-dir", type=click.Path(path_type=Path), default=Path("./autostudio_web_output"))
@click.option("--vertical-bg-dir", type=click.Path(path_type=Path), default=None)
@click.option("--horizontal-bg-dir", type=click.Path(path_type=Path), default=None)
def web_cmd(
    host: str,
    port: int,
    output_dir: Path,
    vertical_bg_dir: Optional[Path],
    horizontal_bg_dir: Optional[Path],
) -> None:
    """Launch the AutoStudio Video MVP web app (no auto-publish)."""
    from aiohttp import web as aiohttp_web
    from autostudio_core.web import create_app

    default_v = Path("/home/jeremy/PhoneShare/backgrounds/vertical")
    default_h = Path("/home/jeremy/PhoneShare/backgrounds/horizontal")
    v_dir = vertical_bg_dir or (default_v if default_v.exists() else None)
    h_dir = horizontal_bg_dir or (default_h if default_h.exists() else None)

    app = create_app(output_dir=output_dir, vertical_bg_dir=v_dir, horizontal_bg_dir=h_dir)
    click.echo(f"AutoStudio Video MVP running at http://{host}:{port}")
    aiohttp_web.run_app(app, host=host, port=port)

