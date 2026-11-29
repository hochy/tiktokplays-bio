# Commercial Product Specification: AutoStudio AI
## Autonomous Multi-Format Video Creation & Direct-to-Studio Distribution Suite

**Version:** 1.0 (Commercial Handoff Document)  
**Date:** November 15, 2026  
**Source Codebase:** `hochy/tiktokplays-bio` (`/home/jeremy/Documents/antigravity/keen-rutherford`)

---

## 1. Product Vision & Executive Summary

**AutoStudio AI** is a local-first desktop application designed for digital creators, faceless channel operators, and social media marketing agencies. It autonomously converts concepts, Reddit drama, text messages, corporate emails, and long-form narratives into fully rendered, algorithmically compliant social videos and photo carousels, and schedules them directly to TikTok Studio and YouTube Studio.

### The Pain Point
Creators spend 15–25 hours per week on:
1. Sourcing high-retention hooks and writing scripts.
2. Generating and synchronizing text-to-speech audio.
3. Sourcing and looping background video without getting flagged for unoriginal content.
4. Manually timing, styling, and rendering subtitle animations in video editors (CapCut/Premiere).
5. Manually uploading, typing captions, selecting cover frames, and configuring date/time pickers in platform web portals.

### The Solution
A single desktop dashboard where a creator selects a content format, configures a schedule, and clicks **"Start Autopilot"**. The engine handles generation, audio synthesis, FFmpeg rendering, and direct-to-browser scheduling through the user's authentic logged-in Chrome session.

---

## 2. Recommended Product Architecture: Local-First Desktop (Tauri / Electron)

```mermaid
flowchart TD
    User["Creator / Agency Operator"] --> DesktopUI["Tauri Desktop UI (React / Tailwind)"]
    
    subgraph LocalMachine["Customer's Local Machine"]
        DesktopUI --> CoreSDK["AutoStudio Core Engine (Node / Python)"]
        CoreSDK --> FFmpeg["Bundled Static FFmpeg (libass, libx264)"]
        CoreSDK --> BrowserDriver["Puppeteer / CDP Connection (Port 9222)"]
        BrowserDriver --> LocalChrome["User's Local Chrome (Residential IP + Cookies)"]
        LocalChrome --> TikTokStudio["TikTok Studio Web Portal"]
        LocalChrome --> YouTubeStudio["YouTube Studio Web Portal"]
    end
    
    subgraph CloudService["AutoStudio Cloud (Centralized)"]
        SelectorHub["Remote Selector Registry (DOM Auto-Healing)"]
        LicenseServer["License & Subscription Auth (Stripe / Whop)"]
        AssetHub["Prompt Templates & Licensed B-Roll Catalog"]
    end
    
    DesktopUI <--> CloudService
```

### Why Local-First Beats Cloud SaaS:
1. **Zero Proxy / Bot Bans:** TikTok and YouTube aggressively detect and ban cloud datacenter IPs (AWS, GCP, DigitalOcean) with CAPTCHAs. Running locally routes requests through the customer's residential IP and existing logged-in browser session.
2. **Zero Server GPU Rendering Costs:** Video encoding occurs on the user's local CPU/GPU, ensuring **>90% software profit margins**.
3. **Account Security:** Users never hand over their Google or TikTok credentials to a third-party server.

---

## 3. Core Engine Components (Existing Codebase Mapping)

| Module | Source Implementation in Repository | Commercial Product Function |
| :--- | :--- | :--- |
| **Story & Script Engines** | `toolkit/reddit_story_generator.py`<br>`toolkit/email_drama_generator.py`<br>`toolkit/text_after_dark_engine.py`<br>`toolkit/generate_longform_story_01.py` | Pluggable prompt templates for 5 viral formats: Reddit drama, Workplace email threads, iMessage text carousels, Suno pop-punk text songs, and 10–60m deep-dive stories. |
| **Visual Card Generators** | `toolkit/reddit_card_generator.py`<br>`toolkit/email_drama_video_engine.py`<br>`toolkit/schedule_photo_carousel.js` | Pillow/Canvas rendering for native UI overlays (Reddit post cards, iOS message bubbles, email client frames, photo carousels). |
| **Audio Synthesizer** | `toolkit/generate_compliant_voiceover.py`<br>`edge-tts` / ChristopherNeural / GuyNeural | High-speed neural speech synthesis generating audio tracks with word-level VTT timestamps. |
| **Compositing & ASS Engine** | `toolkit/render_longform_story_01.py`<br>`toolkit/vtt_to_ass.py`<br>`toolkit/automated_video_engine.py` | Automated ASS subtitle styling (karaoke highlighting, 3-word dynamic chunks, chapter title cards, CTA end banners) burned into video via FFmpeg. |
| **Distribution & Scheduling** | `toolkit/schedule_tiktok_shorts.js`<br>`toolkit/schedule_longform_story_01.js`<br>`toolkit/schedule_photo_carousel.js` | Direct Chrome DevTools Protocol (CDP) automation. Handles Draft.js rich text, native Date/Time pickers, hashtag autocomplete dismissal, and confirmation modals. |
| **Account Isolation** | Verified in `schedule_longform_story_01.js` (`/passport/web/account/info/` check) | Allows running multiple separate accounts (`@tiktokplaygames`, `@fourlights_main`) in parallel tabs without cross-posting. |

---

## 4. Key Product Moats

1. **Full Creator Rewards Program (CRP) Compliance:**
   - Enforces >60-second video duration for RPM monetization.
   - Enforces licensed/original B-roll loops to bypass TikTok's visual hashing unoriginality filter.
   - Uses beat-by-beat generation to eliminate repetitive AI hallucinations.
2. **Multi-Format Versatility:**
   - Not a one-trick pony. Supports vertical 9:16 Shorts, 16:9 Landscape long-form (with native Full-Screen triggers), Photo Carousels, and AI Music/Singing texts.
3. **Resilient DOM Auto-Healing:**
   - The desktop app pulls CSS/XPath selectors from a remote `selectors.json` endpoint. When TikTok tweaks their DOM, the fix is deployed centrally in seconds without client app updates.

---

## 5. Commercial Packaging & Pricing Strategy

### Offering Tiers:
- **Tier 1: Creator / Solopreneur ($79/month or $599/year)**
  - 1 TikTok channel + 1 YouTube channel.
  - Unlimited local video rendering.
  - Standard formats (Reddit, Email, Text Carousels, Long-Form).
- **Tier 2: Growth Agency ($199/month or $1,499/year)**
  - Up to 5 connected channels.
  - Multi-account parallel scheduling.
  - Custom branding, fonts, and licensed B-roll library pack.
  - Priority DOM selector maintenance.
- **Alternative / Immediate Cash Flow: "Channel-as-a-Service" (DFY Managed Agency)**
  - Charge brands/podcasters **$1,500 – $3,000/month** to fully manage and automate their faceless channel growth.

---

## 6. Implementation Roadmap

### Phase 1: Core Engine Modularization (Weeks 1–2)
- Refactor script collection into a unified Python/TypeScript CLI package (`autostudio-core`).
- Standardize configuration schemas (`config.yaml` / `channel.json`).
- Package portable static FFmpeg binaries for macOS (ARM/Intel) and Windows (x64).

### Phase 2: Desktop GUI Build (Weeks 3–4)
- Initialize Tauri + React + Tailwind desktop application.
- Build Content Calendar grid view (month/week view with scheduled cards).
- Build Generation Studio (topic selector, voice picker, visual style dropdown, "One-Click Batch" trigger).
- Build Browser Connection Manager (1-click Chrome debugger launcher on port 9222).

### Phase 3: Cloud Microservices & Licensing (Week 5)
- Deploy Remote Selector Registry on Cloudflare Workers / Supabase.
- Integrate Stripe / Lemon Squeezy / Whop licensing validation.

### Phase 4: Closed Beta & Go-To-Market (Week 6)
- Onboard 10 initial beta users from creator communities (Twitter/X, Discord, Reddit).
- Refine error handling, CAPTCHA detection, and scheduling retries.
