#!/usr/bin/env python3
"""
Downloads master 1600x1600 ultra-high-res product images from TikTok Shop CDN.
"""
import urllib.request
import re
from pathlib import Path
from PIL import Image

OUT_DIR = Path("assets/fistfight_journal")

with open("toolkit/pdp_raw.html", "r", encoding="utf-8", errors="ignore") as f:
    text = f.read()

# Grab unique hashes
matches = re.findall(r'https://p16-oec-general[^\s"\'\\]+~tplv-[^\s"\'\\]+', text)
seen_hashes = set()
downloaded = 0

for u in matches:
    hash_m = re.search(r'/([a-f0-9]{32})~', u)
    if hash_m:
        h = hash_m.group(1)
        if h in seen_hashes:
            continue
        seen_hashes.add(h)
    
    # Request 1600x1600 master resolution
    url_1600 = re.sub(r'~tplv-.*', '~tplv-fhlh96nyum-resize-webp:1600:1600.webp', u)
    downloaded += 1
    dest_webp = OUT_DIR / f"journal_1600_{downloaded:02d}.webp"
    dest_png = OUT_DIR / f"journal_1600_{downloaded:02d}.png"

    try:
        req = urllib.request.Request(url_1600, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as resp:
            data = resp.read()
            dest_webp.write_bytes(data)
            im = Image.open(dest_webp)
            im.save(dest_png)
            print(f"[{downloaded}] Saved {dest_png.name} ({im.size}) - {len(data)} bytes")
    except Exception as e:
        print(f"Failed {url_1600}: {e}")

print(f"Done. Downloaded {downloaded} 1600x1600 master assets.")
