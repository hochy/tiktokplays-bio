"""Zero-install Web App MVP for AutoStudio Video Generation (no auto-publish)."""

from __future__ import annotations

import asyncio
import subprocess
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional

from aiohttp import web

from autostudio_core.audio import synthesize_voiceover
from autostudio_core.backgrounds import clean_background_name, list_backgrounds
from autostudio_core.ffmpeg import FFmpegBinaries, resolve_ffmpeg
from autostudio_core.renderer import render_video
from autostudio_core.stories import check_crp_duration, normalize_spoken_text
from autostudio_core.subtitles import CAPTION_STYLES, vtt_to_ass
from autostudio_core.visuals import generate_reddit_card

VOICES = [
    {"id": "en-US-BrianNeural", "label": "Brian (US Male - Deep Storyteller)"},
    {"id": "en-US-ChristopherNeural", "label": "Christopher (US Male - Crisp)"},
    {"id": "en-US-GuyNeural", "label": "Guy (US Male - Casual)"},
    {"id": "en-US-JennyNeural", "label": "Jenny (US Female - Natural)"},
    {"id": "en-US-AriaNeural", "label": "Aria (US Female - Expressive)"},
]

STARTER_TEMPLATES = [
    {
        "id": "wave_doubling_down",
        "label": "Reddit TIFU: Waving Back for 3 Years",
        "subreddit": "r/tifu",
        "author": "u/RedditWaveGuy",
        "title": "TIFU by waving back at someone who was waving at the person behind me, and doubling down for three years",
        "body": (
            "So about three years ago, I was walking across my college campus when a guy in a bright red hoodie "
            "made direct eye contact with me, smiled, and gave a huge, enthusiastic wave. "
            "Without thinking, I smiled back, waved with both hands, and shouted, 'Hey man, good to see you!' "
            "Right as the words left my mouth, he walked straight past my shoulder and gave a massive bro-hug to a dude "
            "standing directly behind me. I had never seen either of them in my entire life. "
            "Instead of laughing it off like a normal human being, my brain completely panicked. "
            "Every single time I saw Red Hoodie on campus for the next three years, I committed to the bit."
        ),
    },
    {
        "id": "quick_demo",
        "label": "Quick 10s Test Clip (Fast Render)",
        "subreddit": "r/AskReddit",
        "author": "u/DemoCreator",
        "title": "What is the pettiest reason you ever quit a job on the spot?",
        "body": "My manager told me I could not take a five minute break after working a twelve hour shift, so I handed him my badge and walked out.",
    },
]


@dataclass
class RenderJob:
    job_id: str
    status: str = "queued"
    message: str = "Queued for processing"
    output_mp4: Optional[Path] = None
    duration_seconds: float = 0.0
    crp_passed: bool = False
    error: Optional[str] = None
    meta: dict[str, Any] = field(default_factory=dict)


def _ensure_fallback_bg(cache_dir: Path, binaries: FFmpegBinaries, orientation: str) -> Path:
    """Generate a lightweight solid dark background MP4 if no stock backgrounds exist."""
    size = "1080x1920" if orientation == "vertical" else "1920x1080"
    out = cache_dir / f"fallback_{orientation}.mp4"
    if out.is_file() and out.stat().st_size > 1000:
        return out
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            str(binaries.ffmpeg),
            "-y",
            "-f",
            "lavfi",
            "-i",
            f"color=c=#11131a:s={size}:d=3:r=30",
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            str(out),
        ],
        capture_output=True,
        check=True,
    )
    return out


def _run_render_pipeline(
    job: RenderJob,
    payload: dict[str, Any],
    output_root: Path,
    vertical_bg_dir: Optional[Path],
    horizontal_bg_dir: Optional[Path],
    binaries: FFmpegBinaries,
) -> None:
    try:
        work_dir = output_root / job.job_id
        work_dir.mkdir(parents=True, exist_ok=True)

        title = str(payload["title"]).strip()
        body = str(payload["body"]).strip()
        fmt = payload.get("format", "reddit_short")
        orientation = "horizontal" if fmt == "longform" else "vertical"
        voice = payload.get("voice") or "en-US-BrianNeural"
        rate = payload.get("rate") or "+5%"
        style = payload.get("caption_style") or "white_shadow"
        subreddit = payload.get("subreddit") or "r/tifu"
        author = payload.get("author") or "u/Storyteller"
        bg_choice = payload.get("background") or ""

        job.status = "synthesizing"
        job.message = "Generating neural voiceover and timestamps..."
        spoken = normalize_spoken_text(f"{title}. {body}")
        audio_res = synthesize_voiceover(
            text=spoken,
            output_dir=work_dir,
            stem="voiceover",
            provider="edge_tts",
            voice=voice,
            rate=rate,
            binaries=binaries,
        )
        if not audio_res.vtt_path:
            raise RuntimeError("Subtitle VTT generation failed.")

        job.status = "subtitles"
        job.message = "Building styled ASS captions..."
        ass_path = work_dir / "captions.ass"
        vtt_to_ass(
            audio_res.vtt_path,
            ass_path,
            style_key=style,
            orientation=orientation,
        )

        card_path: Optional[Path] = None
        if fmt == "reddit_short":
            job.status = "card"
            job.message = "Rendering Reddit post overlay card..."
            card_path = generate_reddit_card(
                title=title,
                output_path=work_dir / "card.png",
                subreddit=subreddit,
                author=author,
            )

        bgs = list_backgrounds(
            orientation=orientation,
            vertical_dir=vertical_bg_dir,
            horizontal_dir=horizontal_bg_dir,
        )
        chosen_bg = next((b for b in bgs if b.name == bg_choice), None)
        if not chosen_bg:
            chosen_bg = bgs[0] if bgs else _ensure_fallback_bg(output_root / "_cache", binaries, orientation)

        job.status = "rendering"
        job.message = "Compositing video with FFmpeg..."
        out_mp4 = work_dir / f"autostudio_{job.job_id[:8]}.mp4"
        render_video(
            background_path=chosen_bg,
            audio_path=audio_res.audio_path,
            ass_path=ass_path,
            output_path=out_mp4,
            binaries=binaries,
            orientation=orientation,
            card_image_path=card_path,
            preset="veryfast",
            crf=22,
            fps=30,
        )

        crp = check_crp_duration(audio_res.duration_seconds)
        job.output_mp4 = out_mp4
        job.duration_seconds = float(crp["duration_seconds"])
        job.crp_passed = bool(crp["passed"])
        job.status = "completed"
        job.message = "Video ready!"
    except Exception as exc:
        job.status = "failed"
        job.error = str(exc)
        job.message = f"Render failed: {exc}"


def create_app(
    output_dir: Optional[Path] = None,
    vertical_bg_dir: Optional[Path] = None,
    horizontal_bg_dir: Optional[Path] = None,
    binaries: Optional[FFmpegBinaries] = None,
) -> web.Application:
    """Create the aiohttp Video MVP web application."""
    app = web.Application()
    out_root = Path(output_dir) if output_dir else Path("./autostudio_web_output")
    out_root.mkdir(parents=True, exist_ok=True)
    resolved_bins = binaries or resolve_ffmpeg()
    jobs: dict[str, RenderJob] = {}
    static_index = Path(__file__).resolve().parent / "static" / "index.html"

    async def handle_index(_request: web.Request) -> web.Response:
        return web.FileResponse(static_index)

    async def handle_options(_request: web.Request) -> web.Response:
        v_bgs = list_backgrounds("vertical", vertical_dir=vertical_bg_dir)
        h_bgs = list_backgrounds("horizontal", horizontal_dir=horizontal_bg_dir)
        return web.json_response(
            {
                "voices": VOICES,
                "caption_styles": [
                    {"id": k, "label": v["label"]} for k, v in CAPTION_STYLES.items()
                ],
                "formats": [
                    {"id": "reddit_short", "label": "Reddit Story Short (9:16)"},
                    {"id": "voiceover_short", "label": "Voiceover + Captions (9:16)"},
                    {"id": "longform", "label": "Long-Form Landscape (16:9)"},
                ],
                "backgrounds": {
                    "vertical": [
                        {"id": b.name, "label": clean_background_name(b)} for b in v_bgs
                    ],
                    "horizontal": [
                        {"id": b.name, "label": clean_background_name(b)} for b in h_bgs
                    ],
                },
                "templates": STARTER_TEMPLATES,
            }
        )

    async def handle_render(request: web.Request) -> web.Response:
        try:
            payload = await request.json()
        except Exception:
            return web.json_response({"error": "Invalid JSON body"}, status=400)

        title = str(payload.get("title", "")).strip()
        body = str(payload.get("body", "")).strip()
        if not title or not body:
            return web.json_response({"error": "Both 'title' and 'body' are required."}, status=400)

        job_id = uuid.uuid4().hex
        job = RenderJob(job_id=job_id)
        jobs[job_id] = job

        asyncio.create_task(
            asyncio.to_thread(
                _run_render_pipeline,
                job,
                payload,
                out_root,
                vertical_bg_dir,
                horizontal_bg_dir,
                resolved_bins,
            )
        )
        return web.json_response({"job_id": job_id, "status": job.status}, status=202)

    async def handle_job_status(request: web.Request) -> web.Response:
        job_id = request.match_info["job_id"]
        job = jobs.get(job_id)
        if not job:
            return web.json_response({"error": "Job not found"}, status=404)
        return web.json_response(
            {
                "job_id": job.job_id,
                "status": job.status,
                "message": job.message,
                "duration_seconds": job.duration_seconds,
                "crp_passed": job.crp_passed,
                "error": job.error,
                "video_url": f"/api/jobs/{job.job_id}/video" if job.output_mp4 else None,
            }
        )

    async def handle_job_video(request: web.Request) -> web.StreamResponse:
        job_id = request.match_info["job_id"]
        job = jobs.get(job_id)
        if not job or not job.output_mp4 or not job.output_mp4.is_file():
            return web.json_response({"error": "Video not ready"}, status=404)
        headers = {}
        if request.query.get("download") == "1":
            headers["Content-Disposition"] = f'attachment; filename="{job.output_mp4.name}"'
        return web.FileResponse(job.output_mp4, headers=headers)

    app.router.add_get("/", handle_index)
    app.router.add_get("/api/options", handle_options)
    app.router.add_post("/api/render", handle_render)
    app.router.add_get("/api/jobs/{job_id}", handle_job_status)
    app.router.add_get("/api/jobs/{job_id}/video", handle_job_video)
    return app
