#!/usr/bin/env python3
import re
import json
from pathlib import Path

html_path = Path("toolkit/pdp_raw.html")
if not html_path.exists():
    print("HTML not found")
    exit(1)

html = html_path.read_text(encoding="utf-8", errors="ignore")
scripts = re.findall(r"<script[^>]*>(.*?)</script>", html, re.DOTALL)
s22 = scripts[22] if len(scripts) > 22 else ""

# Save s22 to examine or parse
Path("toolkit/pdp_script22.js").write_text(s22, encoding="utf-8")

# Decode escaped slashes
s22_unescaped = s22.replace('\\/', '/')

urls = re.findall(r'https://[^\s"\'\\]+', s22_unescaped)
print("URLs found:", len(urls))
img_urls = [u for u in set(urls) if any(ext in u.lower() for ext in ['.jpg', '.jpeg', '.png', '.webp', '~tplv'])]
print(f"Image URLs ({len(img_urls)}):")
for u in sorted(img_urls)[:15]:
    print("  ", u)

# Search for shop name and product title
title_m = re.findall(r'"title":"(Meeting Notes[^"]+)"', s22)
print("Title match:", title_m)

# Search for price or properties
colors = re.findall(r'"color":\s*"([^"]+)"', s22)
print("Colors:", set(colors))

# Search for description snippets
desc_snippets = re.findall(r'"description":"([^"]+)"', s22)
for d in desc_snippets:
    print("Description snippet:", d[:300])
