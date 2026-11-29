"""Tests for the AutoStudio Video MVP web application."""

from __future__ import annotations

import asyncio
from pathlib import Path

from aiohttp.test_utils import TestClient, TestServer

from autostudio_core.audio import AudioResult
from autostudio_core.web import create_app


def test_web_index_options_and_validation(tmp_path: Path) -> None:
    async def _run() -> None:
        app = create_app(output_dir=tmp_path)
        async with TestClient(TestServer(app)) as client:
            resp = await client.get("/")
            assert resp.status == 200
            html = await resp.text()
            assert "AutoStudio AI — Video MVP" in html

            opt_resp = await client.get("/api/options")
            assert opt_resp.status == 200
            opts = await opt_resp.json()
            assert len(opts["voices"]) >= 1
            assert len(opts["caption_styles"]) == 4
            assert len(opts["templates"]) >= 1

            bad_resp = await client.post("/api/render", json={"title": "", "body": ""})
            assert bad_resp.status == 400

    asyncio.run(_run())


def test_web_render_job_pipeline(tmp_path: Path, monkeypatch) -> None:
    def fake_synthesize(text, output_dir, stem, **_kwargs) -> AudioResult:
        out_dir = Path(output_dir)
        audio = out_dir / f"{stem}.mp3"
        vtt = out_dir / f"{stem}.vtt"
        audio.write_bytes(b"fake-mp3")
        vtt.write_text(
            "WEBVTT\n\n00:00:00.000 --> 00:00:02.000\nHello world test\n",
            encoding="utf-8",
        )
        return AudioResult(
            audio_path=audio,
            vtt_path=vtt,
            align_path=None,
            duration_seconds=2.0,
            provider="edge_tts",
        )

    def fake_render_video(**kwargs) -> Path:
        out = Path(kwargs["output_path"])
        out.write_bytes(b"fake-mp4-bytes")
        return out

    monkeypatch.setattr("autostudio_core.web.synthesize_voiceover", fake_synthesize)
    monkeypatch.setattr("autostudio_core.web.render_video", fake_render_video)

    async def _run() -> None:
        app = create_app(output_dir=tmp_path)
        async with TestClient(TestServer(app)) as client:
            post_resp = await client.post(
                "/api/render",
                json={
                    "format": "reddit_short",
                    "title": "Test Title",
                    "body": "Short test body.",
                    "subreddit": "r/tifu",
                    "author": "u/Tester",
                },
            )
            assert post_resp.status == 202
            job_id = (await post_resp.json())["job_id"]

            job_data = None
            for _ in range(100):
                status_resp = await client.get(f"/api/jobs/{job_id}")
                assert status_resp.status == 200
                job_data = await status_resp.json()
                if job_data["status"] in ("completed", "failed"):
                    break
                await asyncio.sleep(0.05)

            assert job_data is not None
            assert job_data["status"] == "completed"
            assert job_data["video_url"] == f"/api/jobs/{job_id}/video"

            vid_resp = await client.get(job_data["video_url"])
            assert vid_resp.status == 200
            assert await vid_resp.read() == b"fake-mp4-bytes"

    asyncio.run(_run())
