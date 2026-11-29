#!/usr/bin/env python3
"""
Downloads verified visual assets from Wikipedia REST API for Batch 2 of #EntertainmentTea.
"""

import json
import urllib.request
from pathlib import Path

DEST_DIR = Path("/home/jeremy/Documents/antigravity/keen-rutherford/assets/entertainment_tea")
DEST_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 EntertainmentTeaBot/1.0"
}

IMAGES = [
    # Topic 4: Nolan's Secret Movie
    ("nolan_01.jpg", "Christopher_Nolan"),
    ("damon_01.jpg", "Matt_Damon"),
    ("hathaway_01.jpg", "Anne_Hathaway"),
    ("nyongo_01.jpg", "Lupita_Nyong%27o"),
    # Topic 5: RDJ Doctor Doom
    ("rdj_01.jpg", "Robert_Downey_Jr."),
    ("russos_01.jpg", "Russo_brothers"),
    ("doctor_doom_01.jpg", "Doctor_Doom"),
    ("avengers_01.jpg", "Avengers:_Doomsday"),
    # Topic 6: Oscar Race Drama
    ("chalamet_01.jpg", "Timoth%C3%A9e_Chalamet"),
    ("brody_01.jpg", "Adrien_Brody"),
    ("domingo_01.jpg", "Colman_Domingo"),
    ("dylan_01.jpg", "A_Complete_Unknown"),
    ("brutalist_01.jpg", "The_Brutalist"),
    ("bob_dylan_01.jpg", "Bob_Dylan"),
    ("gladiator_01.jpg", "Gladiator_II")
]

def download_image(filename, wiki_title):
    target = DEST_DIR / filename
    if target.exists() and target.stat().st_size > 5000:
        print(f"File exists: {filename} ({target.stat().st_size // 1024} KB)")
        return True

    api_url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{wiki_title}"
    try:
        req = urllib.request.Request(api_url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode())
            img_url = data.get("originalimage", {}).get("source") or data.get("thumbnail", {}).get("source")
            if not img_url:
                print(f"No image URL found for {wiki_title}")
                return False

        # Download actual image bytes
        img_req = urllib.request.Request(img_url, headers=HEADERS)
        with urllib.request.urlopen(img_req, timeout=15) as img_resp:
            content = img_resp.read()
            target.write_bytes(content)
            print(f"Downloaded: {filename} from {wiki_title} ({len(content) // 1024} KB)")
            return True
    except Exception as e:
        print(f"Error downloading {filename} ({wiki_title}): {e}")
        return False

import time

def main():
    print("Downloading visual assets for Batch 2...")
    for fn, title in IMAGES:
        target = DEST_DIR / fn
        if target.exists() and target.stat().st_size > 5000:
            print(f"File exists: {fn} ({target.stat().st_size // 1024} KB)")
            continue
        download_image(fn, title)
        time.sleep(2)
    print("Asset download process completed.")

if __name__ == "__main__":
    main()
