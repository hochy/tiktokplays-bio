"""FFmpeg video compositing engine for vertical (9:16) and horizontal (16:9) formats."""

from __future__ import annotations

import subprocess
from pathlib import Path
from typing import Optional

from autostudio_core.ffmpeg import FFmpegBinaries


def _escape_ass_filter_path(path: Path) -> str:
    """Escape path for FFmpeg libass filter syntax."""
    s = str(path.resolve()).replace("\\", "/")
    return s.replace(":", "\\:")


def render_video(
    background_path: Path,
    audio_path: Path,
    ass_path: Path,
    output_path: Path,
    binaries: FFmpegBinaries,
    orientation: str = "vertical",
    card_image_path: Optional[Path] = None,
    card_duration: float = 4.5,
    preset: str = "medium",
    crf: int = 20,
    fps: int = 60,
) -> Path:
    """Composite looping background, audio, optional cold-open card overlay, and ASS captions."""
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)

    width, height = (1080, 1920) if orientation == "vertical" else (1920, 1080)
    ass_escaped = _escape_ass_filter_path(ass_path)

    cmd: list[str] = [
        str(binaries.ffmpeg),
        "-y",
        "-stream_loop",
        "-1",
        "-i",
        str(background_path),
        "-i",
        str(audio_path),
    ]

    if card_image_path and Path(card_image_path).is_file():
        cmd.extend(["-i", str(card_image_path)])
        filter_complex = (
            f"[0:v]scale={width}:{height}:force_original_aspect_ratio=increase,"
            f"crop={width}:{height},fps={fps}[bg];"
            f"[bg][2:v]overlay=(W-w)/2:(H-h)/2-140:enable='between(t,0,{card_duration:.2f})'[v_card];"
            f"[v_card]ass='{ass_escaped}'[v_out]"
        )
        cmd.extend(["-filter_complex", filter_complex, "-map", "[v_out]", "-map", "1:a"])
    else:
        vf = (
            f"scale={width}:{height}:force_original_aspect_ratio=increase,"
            f"crop={width}:{height},fps={fps},ass='{ass_escaped}'"
        )
        cmd.extend(["-vf", vf, "-map", "0:v", "-map", "1:a"])

    cmd.extend(
        [
            "-c:v",
            "libx264",
            "-preset",
            preset,
            "-crf",
            str(crf),
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-shortest",
            "-movflags",
            "+faststart",
            str(out),
        ]
    )

    subprocess.run(cmd, check=True)
    return out
