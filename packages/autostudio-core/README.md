# `autostudio-core`

Unified Python + Node.js CDP core engine for **AutoStudio AI**.

## Structure

- `src/autostudio_core/config.py`: Standardized Pydantic schemas for `config.yaml` and `channel.json`.
- `src/autostudio_core/ffmpeg.py`: Cross-platform static FFmpeg/FFprobe binary resolver (`darwin-arm64`, `darwin-x64`, `win32-x64`, `linux-x64`).
- `src/autostudio_core/ffmpeg_bundler.py`: Static FFmpeg packager for macOS (ARM/Intel), Windows (x64), and Linux (x64).
- `src/autostudio_core/audio.py`: Neural TTS synthesizer (`edge-tts` and optional `elevenlabs`).
- `src/autostudio_core/subtitles.py`: VTT and word-alignment to styled ASS subtitle converter.
- `src/autostudio_core/visuals.py`: Reddit dark-mode post card generator (Pillow).
- `src/autostudio_core/backgrounds.py`: Configurable vertical/horizontal background video selector.
- `src/autostudio_core/renderer.py`: FFmpeg video compositing engine (9:16 vertical & 16:9 horizontal).
- `src/autostudio_core/stories.py`: Story JSON schema, spoken acronym normalization, and CRP duration compliance check.
- `src/autostudio_core/distributor.py` + `dist_cdp/scheduler.js`: Direct Chrome DevTools Protocol (CDP) scheduler with account isolation and `selectors.json` DOM registry.
- `src/autostudio_core/cli.py`: Unified `autostudio` CLI.

## Quick Start

```bash
PYTHONPATH=packages/autostudio-core/src python3 -m autostudio_core --help
PYTHONPATH=packages/autostudio-core/src python3 -m autostudio_core init --dir ./workspace --handle tiktokplaygames
PYTHONPATH=packages/autostudio-core/src python3 -m autostudio_core validate --config ./workspace/config.yaml --channel ./workspace/channel.json
PYTHONPATH=packages/autostudio-core/src python3 -m autostudio_core ffmpeg bundle --dry-run
```
