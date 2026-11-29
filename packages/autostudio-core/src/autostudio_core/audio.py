"""Neural speech synthesis engine (edge-tts and optional ElevenLabs)."""

from __future__ import annotations

import asyncio
import base64
import json
import os
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from autostudio_core.ffmpeg import FFmpegBinaries


@dataclass(frozen=True)
class AudioResult:
    audio_path: Path
    vtt_path: Optional[Path]
    align_path: Optional[Path]
    duration_seconds: float
    provider: str


def probe_duration(media_path: Path, ffprobe_path: Optional[Path] = None) -> float:
    """Measure media duration in seconds via ffprobe."""
    if not ffprobe_path or not ffprobe_path.is_file():
        return 0.0
    res = subprocess.run(
        [
            str(ffprobe_path),
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(media_path),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    try:
        return float(res.stdout.strip())
    except ValueError:
        return 0.0


async def _synthesize_edge_tts_async(
    text: str,
    audio_path: Path,
    vtt_path: Path,
    voice: str,
    rate: str,
) -> None:
    import edge_tts

    communicate = edge_tts.Communicate(text, voice, rate=rate)
    submaker = edge_tts.SubMaker()
    audio_path.parent.mkdir(parents=True, exist_ok=True)
    with open(audio_path, "wb") as audio_file:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio_file.write(chunk["data"])
            elif chunk["type"] in ("WordBoundary", "SentenceBoundary"):
                submaker.feed(chunk)
    subs_text = submaker.get_vtt() if hasattr(submaker, "get_vtt") else submaker.get_srt()
    vtt_path.write_text(subs_text, encoding="utf-8")


def synthesize_voiceover(
    text: str,
    output_dir: str | Path,
    stem: str,
    provider: str = "edge_tts",
    voice: str = "en-US-BrianNeural",
    rate: str = "+5%",
    elevenlabs_voice_id: str = "pNInz6obpgDQGcFmaJgB",
    binaries: Optional[FFmpegBinaries] = None,
) -> AudioResult:
    """Synthesize speech audio and subtitle/alignment timestamps."""
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    audio_path = out_dir / f"{stem}.mp3"

    if provider == "elevenlabs":
        api_key = os.environ.get("ELEVENLABS_API_KEY")
        if not api_key:
            raise RuntimeError("ELEVENLABS_API_KEY environment variable is required for elevenlabs provider")
        from elevenlabs.client import ElevenLabs

        client = ElevenLabs(api_key=api_key)
        resp = client.text_to_speech.convert_with_timestamps(
            voice_id=elevenlabs_voice_id,
            text=text,
            model_id="eleven_multilingual_v2",
            voice_settings={
                "stability": 0.45,
                "similarity_boost": 0.85,
                "style": 0.35,
                "use_speaker_boost": True,
            },
        )
        audio_path.write_bytes(base64.b64decode(resp.audio_base_64))

        words = _chars_to_words(
            resp.alignment.characters,
            resp.alignment.character_start_times_seconds,
            resp.alignment.character_end_times_seconds,
        )
        align_path = out_dir / f"{stem}_align.json"
        align_path.write_text(json.dumps(words, indent=2), encoding="utf-8")
        duration = words[-1][2] if words else probe_duration(audio_path, binaries.ffprobe if binaries else None)
        return AudioResult(
            audio_path=audio_path,
            vtt_path=None,
            align_path=align_path,
            duration_seconds=duration,
            provider="elevenlabs",
        )

    vtt_path = out_dir / f"{stem}.vtt"
    asyncio.run(_synthesize_edge_tts_async(text, audio_path, vtt_path, voice=voice, rate=rate))
    duration = probe_duration(audio_path, binaries.ffprobe if binaries else None)
    return AudioResult(
        audio_path=audio_path,
        vtt_path=vtt_path,
        align_path=None,
        duration_seconds=duration,
        provider="edge_tts",
    )


def _chars_to_words(
    chars: list[str],
    starts: list[float],
    ends: list[float],
) -> list[tuple[str, float, float]]:
    words: list[tuple[str, float, float]] = []
    curr: list[str] = []
    w_start: Optional[float] = None
    w_end: Optional[float] = None
    for c, s, e in zip(chars, starts, ends):
        if c in (" ", "\n"):
            if curr and w_start is not None and w_end is not None:
                words.append(("".join(curr), round(w_start, 3), round(w_end, 3)))
                curr = []
                w_start, w_end = None, None
        else:
            if w_start is None:
                w_start = s
            w_end = e
            curr.append(c)
    if curr and w_start is not None and w_end is not None:
        words.append(("".join(curr), round(w_start, 3), round(w_end, 3)))
    return words
