#!/usr/bin/env python3
import urllib.request
import os
import re

out_dir = "assets/fistfight_journal"
os.makedirs(out_dir, exist_ok=True)

with open("toolkit/pdp_raw.html", "r", encoding="utf-8", errors="ignore") as f:
    text = f.read()

# Find all ttcdn-us urls
matches = re.findall(r'https://p16-oec-general[^\s"\'\\]+~tplv-[^\s"\'\\]+', text)
unique_urls = list(dict.fromkeys(matches))
print(f"Found {len(unique_urls)} raw CDN image URLs")

# Let's clean URLs and remove duplicate image hashes
seen_hashes = set()
downloaded = 0
for u in unique_urls:
    # Extract the image hash
    hash_match = re.search(r'/([a-f0-9]{32})~', u)
    if hash_match:
        h = hash_match.group(1)
        if h in seen_hashes:
            continue
        seen_hashes.add(h)
    
    # Clean the URL to get high resolution 800x800
    clean_url = re.sub(r'~tplv-.*', '~tplv-fhlh96nyum-resize-webp:800:800.webp', u)
    downloaded += 1
    dest = f"{out_dir}/journal_{downloaded:02d}.webp"
    try:
        req = urllib.request.Request(clean_url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as resp:
            data = resp.read()
            with open(dest, 'wb') as out_f:
                out_f.write(data)
            print(f"[{downloaded}] Saved {dest} ({len(data)} bytes) from {clean_url}")
    except Exception as e:
        print(f"Error downloading {clean_url}: {e}")

print(f"Total downloaded: {downloaded}")
