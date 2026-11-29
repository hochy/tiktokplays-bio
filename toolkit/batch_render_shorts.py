#!/usr/bin/env python3
"""
Batch Renderer for 20 YouTube Shorts for @TiktokPlaysGames
- Uses ElevenLabs Flash v2.5 (0.5x credit rate)
- Generates pixel-perfect Reddit cards
- Adds Channel Branding Stinger (1.5s)
- Option 4 Captions (White text, 6px black outline, 5px shadow)
- Staggers background gameplay offset across videos
- Outputs ready-to-upload MP4s, cover thumbnails, and upload schedule metadata
"""

import os
import sys
import json
import time
import subprocess
from pathlib import Path

# Add parent directory to sys.path so we can import from toolkit
SCRIPT_DIR = Path(__file__).parent.resolve()
sys.path.insert(0, str(SCRIPT_DIR))

from automated_video_engine import build_automated_video, load_env
from background_manager import get_background, get_clean_bg_name

load_env()

import re
import shutil

def get_video_duration(path: Path) -> float:
    try:
        res = subprocess.run([
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(path)
        ], capture_output=True, text=True, check=True)
        return float(res.stdout.strip())
    except Exception:
        return 120.0

DEFAULT_STORIES_FILE = SCRIPT_DIR / "batch_stories_batch2_20.json" if (SCRIPT_DIR / "batch_stories_batch2_20.json").exists() else SCRIPT_DIR / "batch_stories_20.json"
OUTPUT_DIR = Path("/home/jeremy/PhoneShare/youtube_shorts_batch")
COVERS_DIR = OUTPUT_DIR / "covers"

def run_batch(start_idx=0, end_idx=20, force=False, engine="edge", stories_file=None):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    COVERS_DIR.mkdir(parents=True, exist_ok=True)
    
    file_to_use = Path(stories_file) if stories_file else DEFAULT_STORIES_FILE
    with open(file_to_use, "r", encoding="utf-8") as f:
        stories = json.load(f)
        
    total_stories = len(stories)
    batch_match = re.search(r'batch(\d+)', str(file_to_use))
    if batch_match:
        batch_num = int(batch_match.group(1))
    elif stories and "id" in stories[0]:
        num_str = re.sub(r'\D', '', stories[0]["id"])
        batch_num = (int(num_str) - 1) // 20 + 1 if num_str else 1
    else:
        batch_num = 1
    print(f"\n=======================================================")
    print(f"🚀 STARTING YOUTUBE SHORTS BATCH {batch_num} PRODUCTION ({total_stories} VIDEOS)")
    print(f"📖 Stories File: {file_to_use}")
    print(f"📁 Output Directory: {OUTPUT_DIR}")
    print(f"🎙️ TTS Engine: {engine.upper()} (Zero API costs when using EDGE)")
    print(f"🎨 Subtitle Style: Option 4 (Clean White + Deep Shadow)")
    print(f"=======================================================\n")
    
    schedule_data = []
    
    for i, story in enumerate(stories[start_idx:end_idx], start=start_idx):
        short_id = story["id"]
        output_file = OUTPUT_DIR / f"{short_id}.mp4"
        cover_file = COVERS_DIR / f"{short_id}_cover.png"
        
        # Create a descriptive slug filename so TikTok file upload fallback has the full topic
        clean_slug = re.sub(r'[^a-zA-Z0-9]+', '_', story['title'][:40]).strip('_').lower()
        slug_file = OUTPUT_DIR / f"{short_id}_{clean_slug}.mp4"
        
        # Dynamic alternating background across videos
        chosen_bg = get_background("vertical", seed_index=i)
        chosen_bg_name = get_clean_bg_name(chosen_bg)

        # Calculate dynamic background offset so each video starts at a unique, action-packed moment
        bg_dur = get_video_duration(chosen_bg)
        safe_max = max(10.0, bg_dur - 10.0)
        bg_offset = round((17.3 * (i + 1) + (abs(hash(short_id)) % 43)) % safe_max, 1)
        
        print(f"\n[{i+1}/{total_stories}] Processing {short_id}: {story['title'][:55]}... [BG: {chosen_bg_name}]")
        
        if output_file.exists() and not force:
            print(f"⏩ Video already exists: {output_file} (Skipping render, use --force to overwrite)")
        else:
            try:
                t0 = time.time()
                # Select voice based on engine
                if engine == "elevenlabs":
                    chosen_voice = story.get("voice_id", "pNInz6obpgDQGcFmaJgB")
                else:
                    chosen_voice = story.get("voice", "en-US-BrianNeural")
                    
                build_automated_video(
                    story_data=story,
                    output_filename=str(output_file),
                    voice=chosen_voice,
                    engine=engine,
                    caption_style="white_shadow",
                    include_intro=True,
                    force_tts=force,
                    model="eleven_flash_v2_5",
                    bg_offset=bg_offset,
                    bg_video=str(chosen_bg),
                    bg_index=i
                )
                render_time = time.time() - t0
                print(f"⚡ Rendered {short_id}.mp4 in {render_time:.1f}s")
            except Exception as e:
                print(f"❌ Error rendering {short_id}: {e}")
                import traceback
                traceback.print_exc()
                continue
                
        # Create hard link / copy for descriptive slug
        if output_file.exists() and not slug_file.exists():
            try:
                os.link(output_file, slug_file)
            except Exception:
                shutil.copyfile(output_file, slug_file)
                
        # Prepare upload metadata
        clean_title = f"{story['title'][:85]} #shorts"
        description = (
            f"{story['title']}\n\n"
            f"Story from {story['subreddit']} by {story['author']}.\n\n"
            f"🎮 Follow @TiktokPlaysGames for daily Reddit stories and gaming highlights!\n"
            f"🔗 Check our channel header for our full gaming and audio setup.\n\n"
            f"{' '.join(story['tags'])}"
        )
        pinned_comment = (
            f"What would you have done in this situation? Let us know below! 👇\n"
            f"Check @TiktokPlaysGames bio header for our gaming headset setup!"
        )
        
        # TikTok specific caption with full title and hashtags
        tiktok_caption = f"{story['title'][:120]} {' '.join(story['tags'])}"
        
        schedule_data.append({
            "index": i + 1,
            "id": short_id,
            "file_path": str(output_file),
            "slug_file_path": str(slug_file),
            "cover_path": str(cover_file),
            "subreddit": story["subreddit"],
            "scheduled_slot": story["scheduled_slot"],
            "title": clean_title,
            "description": description,
            "tiktok_caption": tiktok_caption,
            "pinned_comment": pinned_comment,
            "tags": story["tags"],
            "background_theme": chosen_bg_name,
            "background_file": chosen_bg.name,
            "schedule": story.get("schedule", {}),
            "related_vol": story.get("related_vol", (batch_num - 1) * 2 + (1 if i < 10 else 2))
        })
        
    # Save metadata schedule JSON
    meta_name = f"shorts_batch{batch_num}_metadata.json"
    meta_json = OUTPUT_DIR / meta_name
    meta_json.write_text(json.dumps(schedule_data, indent=2), encoding="utf-8")
    print(f"\n📋 Saved scheduling metadata: {meta_json}")
    
    # Save markdown schedule
    md_content = [f"# 📅 YouTube Shorts Batch {batch_num} 7-Day Posting Schedule (@TiktokPlaysGames)\n\n"]
    md_content.append("| Day & Time | Short ID | Title | Subreddit | Background | Status |\n")
    md_content.append("|---|---|---|---|---|---|\n")
    for item in schedule_data:
        md_content.append(f"| **{item['scheduled_slot']}** | `{item['id']}` | {item['title'][:45]}... | `{item['subreddit']}` | {item.get('background_theme', 'Gameplay')} | Ready |\n")
    
    md_content.append("\n## Upload Instructions\n")
    md_content.append("1. Upload each MP4 file to [YouTube Studio](https://studio.youtube.com).\n")
    md_content.append(f"2. Set Title and Description from `{meta_name}`.\n")
    md_content.append("3. Under Visibility, select **Schedule** and set the indicated Day & Time.\n")
    md_content.append("4. Add the pinned comment pointing to `@TiktokPlaysGames` bio link.\n")
    
    md_file = OUTPUT_DIR / f"SCHEDULE_BATCH{batch_num}.md"
    md_file.write_text("".join(md_content), encoding="utf-8")
    print(f"📋 Saved human-readable schedule: {md_file}")
    print(f"\n🎉 ALL BATCH TASKS FINISHED!\n")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Batch Render 20 YouTube Shorts")
    parser.add_argument("--start", type=int, default=0, help="Start story index (0-19)")
    parser.add_argument("--end", type=int, default=20, help="End story index (1-20)")
    parser.add_argument("--stories-file", default=None, help="Path to stories JSON file")
    parser.add_argument("--engine", default="edge", choices=["edge", "elevenlabs"], help="TTS Engine (default: edge for 100%% free)")
    parser.add_argument("--force", action="store_true", help="Force re-rendering of existing videos")
    args = parser.parse_args()
    
    run_batch(start_idx=args.start, end_idx=args.end, force=args.force, engine=args.engine, stories_file=args.stories_file)
