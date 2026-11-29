import json
import sys
from pathlib import Path

# Add toolkit dir to path so text_song_engine can be imported
sys.path.insert(0, str(Path(__file__).parent))
from text_song_engine import render_story_from_json, get_audio_duration

def main():
    stories_dir = Path("stories/text_songs")
    story_files = []
    for i in range(21, 35):
        matches = sorted(stories_dir.glob(f"story_{i}_*.json"))
        if matches:
            story_files.append(matches[0])

    print(f"🎬 Batch rendering {len(story_files)} stories (21 to 34) for FourLights Batch 3...")

    missing_audio = []
    for s_path in story_files:
        data = json.loads(s_path.read_text(encoding="utf-8"))
        audio_file = Path(data.get("audio_file", ""))
        if not audio_file.exists():
            missing_audio.append((data.get("id"), audio_file.name))

    if missing_audio:
        print("\n⚠️ The following audio files are not yet present in /home/jeremy/PhoneShare/text_song_test/:")
        for s_id, fname in missing_audio:
            print(f"  - [{s_id}] {fname}")
        print("\nPlease generate audio in Suno using PROMPTS_BATCH3.md before rendering.\n")

    rendered_count = 0
    for s_path in story_files:
        data = json.loads(s_path.read_text(encoding="utf-8"))
        audio_file = Path(data.get("audio_file", ""))
        if not audio_file.exists():
            continue

        print(f"\n=======================================================")
        print(f"Rendering: {s_path.name} | Cover Badge: [{data.get('cover_title')}]")
        print(f"=======================================================")

        render_story_from_json(s_path)

        out_mp4 = Path(data["output_file"])
        if out_mp4.exists():
            dur = get_audio_duration(out_mp4)
            sz = out_mp4.stat().st_size / (1024 * 1024)
            print(f"✅ Success: {out_mp4.name} | Duration: {dur:.1f}s | Size: {sz:.2f} MB")
            rendered_count += 1
        else:
            print(f"❌ Failed to find output: {out_mp4}")

    print(f"\n🎉 {rendered_count}/{len(story_files)} Batch 3 videos rendered!")

if __name__ == "__main__":
    main()
