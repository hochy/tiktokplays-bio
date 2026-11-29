import json
from pathlib import Path

stories_dir = Path("stories/text_songs")
out_md = Path("/home/jeremy/PhoneShare/text_song_test/PROMPTS_BATCH2.md")

lines = ["# Text-to-Song Batch 2: Suno & Lyria Generation Prompts (Stories 11-20)\n\n"]

for idx in range(11, 21):
    candidates = list(stories_dir.glob(f"story_{idx:02d}_*.json"))
    if not candidates:
        continue
    story = json.loads(candidates[0].read_text(encoding="utf-8"))
    lines.append(f"## Story {idx}: {story['title']}\n")
    lines.append(f"**Style Prompt:** `{story['style_prompt']}`\n\n")
    lines.append(f"**Hook:** {story['hook']}\n\n")
    lines.append(f"**Target Audio File:** `{Path(story['audio_file']).name}`\n\n")
    lines.append("```text\n")
    for m_i, m in enumerate(story['messages'], start=1):
        lines.append(f"[Verse {m_i}]\n")
        lines.append(f"{m['text']}\n\n")
    lines.append("```\n\n---\n\n")

out_md.write_text("".join(lines), encoding="utf-8")
print(f"✅ Successfully wrote {out_md} with all 10 story prompts.")
