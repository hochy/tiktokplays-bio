# 🎬 TikTok & YouTube Shorts Background Video Guide

A comprehensive guide for generating, processing, and managing high-retention background gameplay footage for automated TikTok, YouTube Shorts, and YouTube Long-Form compilation video pipelines.

---

## 1. Our Pipeline & Codebase

### Repository Info
- **Repository**: [`git@github.com:hochy/tiktokplays-bio.git`](https://github.com/hochy/tiktokplays-bio)
- **Local Path**: `/home/jeremy/Documents/antigravity/keen-rutherford`

### Core Scripts in `toolkit/`
1. **`toolkit/prepare_backgrounds.py`**
   - Ingestion and transcoding pipeline.
   - Uses `yt-dlp` to download clip sections (`--download-sections "*00:00-02:30"`) from Creative Commons / No-Copyright sources.
   - Converts raw footage into two pre-rendered libraries via multi-threaded `ffmpeg`:
     - Vertical 9:16 (1080x1920 @ 60fps)
     - Horizontal 16:9 (1920x1080 @ 60fps)
2. **`toolkit/background_manager.py`**
   - Automatically scans and indexes all backgrounds in the library directories.
   - Implements deterministic round-robin cycling (`seed_index=i`) or randomized selection to guarantee **zero consecutive repetitions** across batch renders.
   - Maps raw filenames to clean display labels (e.g., `gta_mega_ramp.mp4` -> `"GTA V Mega Ramp"`).
3. **`toolkit/automated_video_engine.py`**
   - Dynamic video rendering engine.
   - Accepts `bg_video`, `bg_index`, or `bg_type`, dynamically resolves the background from the manager, loops it seamlessly with `-stream_loop -1`, applies dynamic seeking offsets (`bg_offset`), overlays Reddit title cards, and burns ASS word-level subtitles.
4. **`toolkit/batch_render_shorts.py`**
   - Cycles through the 5 background styles consecutively across the 20-video weekly batch and logs the background theme in the metadata schedule.

### Asset Storage Directories
- **Vertical (9:16 Shorts/TikTok)**: `/home/jeremy/PhoneShare/backgrounds/vertical/`
- **Horizontal (16:9 Long-Form Compilations)**: `/home/jeremy/PhoneShare/backgrounds/horizontal/`

---

## 2. Other Open-Source Repositories That Do This

If you want to study alternative architectures, scrapers, or community implementations:

1. **[elebumm/RedditVideoMakerBot](https://github.com/elebumm/RedditVideoMakerBot)**
   - *The industry standard open-source Reddit-to-TikTok generator.*
   - Automatically downloads Minecraft parkour, GTA V ramps, or Subway Surfers footage using `yt-dlp`.
   - Configuration via `config.toml` -> `background_video`.
2. **[FujiwaraChoki/MoneyPrinter](https://github.com/FujiwaraChoki/MoneyPrinter)** / **[MoneyPrinterTurbo](https://github.com/FujiwaraChoki/MoneyPrinterTurbo)**
   - Automated AI Shorts generator with background search, video clipping, and voiceover synchronization.
3. **[fugwenna/StorySync](https://github.com/fugwenna/StorySync)**
   - Specialized Reddit story to TikTok engine with background management and ASS subtitle styling.
4. **[SamurAIGPT/AI-Youtube-Shorts-Generator](https://github.com/SamurAIGPT/AI-Youtube-Shorts-Generator)**
   - Shorts pipeline utilizing Pexels API + YouTube CC footage for automated video generation.

---

## 3. High-Retention Background Themes & Sources

### Active Gameplay Themes
1. **Subway Surfers**: High optical flow, fast-paced center-rail movement (proven top TikTok retention).
2. **GTA V Mega Ramp**: Car parkour, high-speed jumps, stunt tracks, colorful ramps.
3. **Kinetic Sand ASMR**: Hypnotic cutting, slicing, squishing loops with high visual satisfaction.
4. **BeamNG.drive**: Soft-body physics car crashes, obstacle courses, suspension tests.
5. **Minecraft Parkour**: Classic spiral jump runs on void/custom maps.

### Where to Find Raw Footage

#### A. YouTube No-Copyright / Creative Commons
Search YouTube with high-definition and copyright-free filters:
- `"Subway Surfers no copyright gameplay 60fps 4k"`
- `"GTA 5 mega ramp no copyright gameplay 60fps"`
- `"BeamNG drive mega ramp car crash no copyright"`
- `"Satisfying kinetic sand cutting ASMR no copyright 4k"`
- `"Minecraft parkour gameplay no copyright 60fps"`
- `"CS:GO surf no copyright gameplay 60fps"`

**Recommended Channels:**
- **BBChannel**: Clean Subway Surfers 1080p/4K 60fps gameplay without watermarks.
- **Avenge Parkour**: Minecraft parkour clips without intros, HUDs, or overlays.
- **NoCopyrightGameplays** / **FreeHDGameplays**: Stunt ramps, racing loops, and GTA parkour.
- **Satisfying Visuals / ASMR Factory**: Soap cutting, kinetic sand, and hydraulic press loops.

#### B. Self-Recording (100% Algorithmic Safety & Unique Content)
Generating your own original gameplay avoids automated YouTube/TikTok duplicate content flags:
- **Minecraft**: Install Minecraft Java with *Replay Mod* and *Baritone* (AI pathfinding bot). Let the bot run infinite parkour courses while recording at 60fps in OBS.
- **BeamNG.drive**: Record replay mode on community steam workshop ramp maps with traffic/AI vehicles.
- **GTA V (PC)**: Use Director Mode or Menyoo trainer on community stunt maps with invincibility enabled.

#### C. Free Stock Video Platforms
- **Pexels Video** ([pexels.com/videos](https://www.pexels.com/videos/)): Search `"hypnotic loop"`, `"abstract 3D"`, `"kinetic sand"`, `"relaxing visual"`.
- **Pixabay** ([pixabay.com/videos](https://pixabay.com/videos/)): Free 4K loops with commercial licensing.
- **Mixkit** ([mixkit.co/free-stock-video](https://mixkit.co/free-stock-video/)): Dedicated vertical stock video category.

---

## 4. Technical Encoding Specifications

To prevent rendering bottlenecks during video generation, background videos are **pre-transcoded** into final target resolutions and frame rates.

### Target Specifications
| Property | Vertical (Shorts/TikTok) | Horizontal (Compilations) |
|---|---|---|
| **Resolution** | `1080x1920` (9:16) | `1920x1080` (16:9) |
| **Framerate** | `60 fps` | `60 fps` |
| **Codec** | H.264 (`libx264`) | H.264 (`libx264`) |
| **Rate Control** | CRF 20 (`-crf 20`) | CRF 20 (`-crf 20`) |
| **Preset** | `veryfast` | `veryfast` |
| **Audio** | Strip audio (`-an`) | Strip audio (`-an`) |
| **Duration** | 2 min 30 sec (`*00:00-02:30`) | 2 min 30 sec (`*00:00-02:30`) |

### Production FFmpeg & yt-dlp Commands

#### Step 1: Download Specific Section (Fast, Low Bandwidth)
```bash
yt-dlp \
  -f "bestvideo[height<=1080][vcodec^=avc1]/bestvideo[height<=1080]/best[height<=1080]" \
  --download-sections "*00:00-02:30" \
  "<YOUTUBE_URL>" \
  -o "/tmp/raw_bg.mp4"
```

#### Step 2: Format to 1080x1920 60fps Vertical (Center-Crop)
```bash
ffmpeg -y -threads 16 \
  -i /tmp/raw_bg.mp4 \
  -vf "crop=ih*9/16:ih,scale=1080:1920,fps=60" \
  -c:v libx264 -preset veryfast -threads 16 -crf 20 -an \
  /home/jeremy/PhoneShare/backgrounds/vertical/<theme_name>.mp4
```

#### Step 3: Format to 1920x1080 60fps Horizontal
```bash
ffmpeg -y -threads 16 \
  -i /tmp/raw_bg.mp4 \
  -vf "scale=1920:1080,fps=60" \
  -c:v libx264 -preset veryfast -threads 16 -crf 20 -an \
  /home/jeremy/PhoneShare/backgrounds/horizontal/<theme_name>.mp4
```

---

## 5. Copy-Paste Prompt to Teach Claude

Use the prompt below whenever asking Claude to process new backgrounds or build background automation:

```markdown
I have a video generation pipeline in repo `hochy/tiktokplays-bio` (local path: `/home/jeremy/Documents/antigravity/keen-rutherford`).
I need you to generate and prepare high-retention background videos for TikTok/YouTube Shorts (9:16 vertical) and YouTube Long-Form Compilations (16:9 horizontal).

Specs:
1. Target vertical format: 1080x1920, 60fps, H.264, CRF 20, no audio (-an), 2m30s duration.
2. Target horizontal format: 1920x1080, 60fps, H.264, CRF 20, no audio (-an), 2m30s duration.
3. Storage paths:
   - Vertical: `/home/jeremy/PhoneShare/backgrounds/vertical/<name>.mp4`
   - Horizontal: `/home/jeremy/PhoneShare/backgrounds/horizontal/<name>.mp4`
4. Pipeline modules:
   - `toolkit/prepare_backgrounds.py`: Automated ingestion via yt-dlp and ffmpeg.
   - `toolkit/background_manager.py`: Discovers backgrounds and handles round-robin alternation via `seed_index` so no consecutive videos share the same theme.
   - `toolkit/automated_video_engine.py`: Takes the background and overlays title cards, ASS subtitles, and branding.

Workflow to add a new background theme:
1. Download 2.5 minutes with yt-dlp:
   yt-dlp -f "bestvideo[height<=1080][vcodec^=avc1]/bestvideo[height<=1080]/best[height<=1080]" --download-sections "*00:00-02:30" "<URL>" -o "/tmp/raw_<theme>.mp4"
2. Encode vertical 1080x1920:
   ffmpeg -y -threads 16 -i "/tmp/raw_<theme>.mp4" -vf "crop=ih*9/16:ih,scale=1080:1920,fps=60" -c:v libx264 -preset veryfast -threads 16 -crf 20 -an "/home/jeremy/PhoneShare/backgrounds/vertical/<theme>.mp4"
3. Encode horizontal 1920x1080:
   ffmpeg -y -threads 16 -i "/tmp/raw_<theme>.mp4" -vf "scale=1920:1080,fps=60" -c:v libx264 -preset veryfast -threads 16 -crf 20 -an "/home/jeremy/PhoneShare/backgrounds/horizontal/<theme>.mp4"
4. Add theme name mapping in `toolkit/background_manager.py` NAME_MAP dictionary if needed.
```
