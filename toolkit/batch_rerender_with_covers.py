import json
import sys
from pathlib import Path

# Add toolkit dir to path so text_song_engine can be imported
sys.path.insert(0, str(Path(__file__).parent))
from text_song_engine import render_story_from_json, get_audio_duration

TITLES = {
    "story_14": "WEDDING PLUS-ONE CHARGE",
    "story_15": "ROOMMATE MILK AUDIT",
    "story_16": "SQUAT RACK RESERVER",
    "story_17": "FB MARKETPLACE SCAM",
    "story_18": "WI-FI PASSWORD NOTICE",
    "story_19": "POTLUCK DEFICIT INVOICE",
    "story_20": "BARBER NO-SHOW FEE"
}

def main():
    stories_dir = Path("stories/text_songs")
    story_files = []
    for i in range(14, 21):
        matches = sorted(stories_dir.glob(f"story_{i}_*.json"))
        if matches:
            story_files.append(matches[0])

    print(f"🎬 Batch re-rendering {len(story_files)} stories (14 to 20) with Large TikTok Red Badge Cover frames...")

    for s_path in story_files:
        data = json.loads(s_path.read_text(encoding="utf-8"))
        s_id = data.get("id")
        cover_title = TITLES.get(s_id, data.get("title", "").upper())
        data["cover_title"] = cover_title
        s_path.write_text(json.dumps(data, indent=2), encoding="utf-8")

        print(f"\n=======================================================")
        print(f"Rendering: {s_path.name} | Cover Badge: [{cover_title}]")
        print(f"=======================================================")

        render_story_from_json(s_path)

        out_mp4 = Path(data["output_file"])
        if out_mp4.exists():
            dur = get_audio_duration(out_mp4)
            sz = out_mp4.stat().st_size / (1024 * 1024)
            print(f"✅ Success: {out_mp4.name} | Duration: {dur:.1f}s | Size: {sz:.2f} MB")
        else:
            print(f"❌ Failed to find output: {out_mp4}")

    print("\n🎉 All 7 text message song videos successfully re-rendered with Large TikTok covers!")

if __name__ == "__main__":
    main()
