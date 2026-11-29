#!/usr/bin/env python3
"""
Generate 100% compliant voiceover for Sock Demon Supply Fistfight Journal
Uses ElevenLabs with word-level timestamps.
"""

import os
import sys
import json
import base64
from pathlib import Path
from elevenlabs.client import ElevenLabs

WORKSPACE = Path("/home/jeremy/Documents/antigravity/keen-rutherford")
ENV_FILE = WORKSPACE / ".env"
ASSETS_DIR = WORKSPACE / "assets/fistfight_journal"
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

# Load API key
if ENV_FILE.exists():
    for line in ENV_FILE.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip("\"'"))

API_KEY = os.environ.get("ELEVENLABS_API_KEY")
if not API_KEY:
    sys.exit("ERROR: ELEVENLABS_API_KEY not found in .env")

SCRIPT_TEXT = (
    "Next time someone schedules a one-hour meeting that should have been a thirty-second email, do not say a word. "
    "Just slide this onto the conference table. "
    "This is the \"This Meeting Could Have Been a Fistfight\" vegan leather journal from Sock Demon Supply. "
    "It is laser-engraved with bold high-contrast lettering, and you can even personalize it with your coworker's name at the bottom. "
    "Inside, you get one hundred and twelve lined pages with a satin ribbon bookmark, all in a compact size that fits right in your work bag. "
    "It even arrives packaged in a sleek black gift box, making it the ultimate coworker gag gift. "
    "Tap the orange cart below to pick your leather style before your next status call."
)

def main():
    client = ElevenLabs(api_key=API_KEY)
    voice_id = "pNInz6obpgDQGcFmaJgB" # Adam (clear, conversational, slightly dry humor tone)

    print(f"Synthesizing voiceover with ElevenLabs ({voice_id})...")
    resp = client.text_to_speech.convert_with_timestamps(
        voice_id=voice_id,
        text=SCRIPT_TEXT,
        model_id="eleven_multilingual_v2",
        voice_settings={
            "stability": 0.45,
            "similarity_boost": 0.85,
            "style": 0.15,
            "use_speaker_boost": True
        }
    )

    audio_bytes = base64.b64decode(resp.audio_base_64)
    out_audio = ASSETS_DIR / "voiceover_fistfight.mp3"
    out_audio.write_bytes(audio_bytes)
    print(f"Saved audio: {out_audio} ({len(audio_bytes)} bytes)")

    # Save alignment / timestamps
    alignment_data = {
        "text": SCRIPT_TEXT,
        "alignment": resp.alignment.model_dump() if hasattr(resp.alignment, "model_dump") else resp.alignment.__dict__
    }
    out_align = ASSETS_DIR / "alignment_fistfight.json"
    out_align.write_text(json.dumps(alignment_data, indent=2))
    print(f"Saved alignment timestamps: {out_align}")

if __name__ == "__main__":
    main()
