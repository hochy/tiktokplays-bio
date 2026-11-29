import os
import subprocess
import json
from pathlib import Path

OUT_DIR = Path("/home/jeremy/.gemini/antigravity/brain/168244b0-fe53-4ca8-8a8d-7adba60ad03d")
OUT_DIR.mkdir(parents=True, exist_ok=True)

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<style>
  * {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  }
  body {
    width: 1080px;
    height: 1920px;
    background-color: #0F0F12;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    padding: 60px 48px;
    color: #111;
  }
  
  /* Top Category Hook Badge */
  .category-pill {
    background: rgba(255, 255, 255, 0.12);
    border: 1px solid rgba(255, 255, 255, 0.2);
    backdrop-filter: blur(20px);
    color: #FFFFFF;
    font-size: 26px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    padding: 14px 32px;
    border-radius: 40px;
    margin-bottom: 40px;
    display: flex;
    align-items: center;
    gap: 12px;
  }
  .category-pill .dot {
    width: 12px;
    height: 12px;
    border-radius: 50%;
    background-color: #FF3B30;
  }

  /* Mail Client Card Container */
  .mail-card {
    width: 100%;
    max-width: 980px;
    background: #FFFFFF;
    border-radius: 36px;
    box-shadow: 0 30px 80px rgba(0, 0, 0, 0.45);
    overflow: hidden;
    display: flex;
    flex-direction: column;
  }

  /* Mail Header Bar (iOS / macOS Style) */
  .mail-top-bar {
    background: #F7F7F8;
    border-bottom: 1px solid #E5E5EA;
    padding: 24px 36px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  .app-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    color: #8E8E93;
    font-size: 24px;
    font-weight: 600;
  }
  .app-brand svg {
    width: 28px;
    height: 28px;
    fill: #007AFF;
  }
  .slide-counter {
    background: #E5E5EA;
    color: #3A3A3C;
    font-size: 22px;
    font-weight: 700;
    padding: 6px 18px;
    border-radius: 20px;
  }

  /* Email Metadata Section */
  .mail-meta {
    padding: 36px 44px 28px 44px;
    border-bottom: 1px solid #F2F2F7;
    display: flex;
    align-items: flex-start;
    gap: 24px;
  }
  .avatar {
    width: 80px;
    height: 80px;
    border-radius: 50%;
    background: linear-gradient(135deg, __AVATAR_BG1__, __AVATAR_BG2__);
    color: #FFFFFF;
    font-size: 32px;
    font-weight: 700;
    display: flex;
    justify-content: center;
    align-items: center;
    flex-shrink: 0;
    box-shadow: 0 6px 16px rgba(0,0,0,0.12);
  }
  .meta-content {
    flex-grow: 1;
    display: flex;
    flex-direction: column;
    gap: 6px;
  }
  .meta-row-top {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
  }
  .sender-name {
    font-size: 34px;
    font-weight: 700;
    color: #000000;
    letter-spacing: -0.5px;
  }
  .timestamp {
    font-size: 24px;
    font-weight: 500;
    color: #8E8E93;
  }
  .recipient-line {
    font-size: 25px;
    color: #636366;
  }
  .recipient-line span {
    color: #007AFF;
    font-weight: 500;
  }
  .cc-line {
    font-size: 22px;
    color: #8E8E93;
    margin-top: 2px;
  }
  .cc-line span {
    color: #3A3A3C;
    font-weight: 500;
  }

  /* Subject Line */
  .subject-bar {
    padding: 24px 44px;
    border-bottom: 2px solid #F2F2F7;
  }
  .subject-text {
    font-size: 38px;
    font-weight: 800;
    color: #1C1C1E;
    line-height: 1.25;
    letter-spacing: -0.5px;
  }

  /* Body Content */
  .mail-body {
    padding: 44px;
    font-size: 32px;
    line-height: 1.55;
    color: #2C2C2E;
    white-space: pre-wrap;
    font-weight: 400;
  }
  .mail-body p {
    margin-bottom: 28px;
  }

  /* Call To Action Footer */
  .swipe-hint {
    margin-top: 48px;
    display: flex;
    align-items: center;
    gap: 16px;
    color: #FFFFFF;
    font-size: 28px;
    font-weight: 600;
    opacity: 0.85;
    letter-spacing: 0.5px;
  }
  .swipe-hint svg {
    width: 32px;
    height: 32px;
    fill: #FFFFFF;
    animation: bounce 1.5s infinite;
  }
</style>
</head>
<body>

<div class="category-pill">
  <div class="dot"></div>
  __CATEGORY__
</div>

<div class="mail-card">
  <div class="mail-top-bar">
    <div class="app-brand">
      <svg viewBox="0 0 24 24"><path d="M20 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z"/></svg>
      Inbox
    </div>
    <div class="slide-counter">__SLIDE_NUM__</div>
  </div>

  <div class="mail-meta">
    <div class="avatar">__INITIALS__</div>
    <div class="meta-content">
      <div class="meta-row-top">
        <div class="sender-name">__SENDER_NAME__</div>
        <div class="timestamp">__TIMESTAMP__</div>
      </div>
      <div class="recipient-line">To: <span>__RECIPIENT__</span></div>
      __CC_HTML__
    </div>
  </div>

  <div class="subject-bar">
    <div class="subject-text">__SUBJECT__</div>
  </div>

  <div class="mail-body">__BODY__</div>
</div>

<div class="swipe-hint">
  __SWIPE_TEXT__
  <svg viewBox="0 0 24 24"><path d="M8.59 16.59L13.17 12 8.59 7.41 10 6l6 6-6 6-1.41-1.41z"/></svg>
</div>

</body>
</html>
"""

SLIDES = [
    {
        "category": "WORKPLACE DRAMA • PTO DENIAL",
        "slide_num": "1 / 3",
        "initials": "BT",
        "avatar_bg1": "#FF3B30",
        "avatar_bg2": "#C81E1E",
        "sender_name": "Brad Thornton",
        "timestamp": "Yesterday at 8:42 AM",
        "recipient": "Alex Miller <a.miller@apexlogistics.com>",
        "cc": "None",
        "subject": "RE: Notice of Resignation & Unapproved Absence",
        "body": "Alex,\n\nI noticed you were absent from your desk for the 8:30 AM departmental sync this morning.\n\nPer company guidelines, employees may NOT utilize accrued PTO during their two-week transition notice. Your resignation is not formally accepted until you conduct full in-person handover meetings with your replacement.\n\nYou are required in the office tomorrow by 8:00 AM sharp, or we will classify this as job abandonment, terminate you for cause, and forfeit your remaining Q3 commissions.\n\nBrad Thornton\nVP of Global Operations",
        "swipe_text": "SWIPE FOR THE REPLY"
    },
    {
        "category": "WORKPLACE DRAMA • THE CLAPBACK",
        "slide_num": "2 / 3",
        "initials": "AM",
        "avatar_bg1": "#007AFF",
        "avatar_bg2": "#0040AA",
        "sender_name": "Alex Miller",
        "timestamp": "Yesterday at 9:15 AM",
        "recipient": "Brad Thornton <b.thornton@apexlogistics.com>",
        "cc": "HR Inquiries <hr@apexlogistics.com>, Legal Compliance <legal@apexlogistics.com>",
        "subject": "RE: Notice of Resignation & Unapproved Absence",
        "body": "Brad,\n\nPer state labor statute § 227.3, accrued PTO constitutes earned wages and cannot be withheld or forfeited under any circumstances upon separation.\n\nFurthermore, my employment agreement explicitly designates my role as at-will. A two-week notice is a professional courtesy, not an executive hostage situation.\n\nI have copied corporate HR and legal counsel on this thread. If my final paycheck and full commission ($8,450) are not direct-deposited by Friday 5:00 PM, my attorney will immediately file a formal wage claim seeking treble damages and penalty fees.\n\nI am currently boarding a flight to Cabo. Do not email this personal address again.\n\nBest regards,\nAlex",
        "swipe_text": "SWIPE FOR HR'S REACTION"
    },
    {
        "category": "WORKPLACE DRAMA • CORPORATE RETREAT",
        "slide_num": "3 / 3",
        "initials": "JV",
        "avatar_bg1": "#34C759",
        "avatar_bg2": "#1E7E34",
        "sender_name": "Jessica Vance",
        "timestamp": "Yesterday at 10:04 AM",
        "recipient": "Alex Miller <a.miller@apexlogistics.com>",
        "cc": "Brad Thornton <b.thornton@apexlogistics.com>, Executive Committee",
        "subject": "RE: Notice of Resignation & Unapproved Absence",
        "body": "Dear Alex,\n\nPlease completely disregard Brad's earlier message. His communication was sent without authorization from People & Culture and directly violates our executive conduct standards.\n\nYour full accrued PTO balance ($4,620) along with your Q3 commission ($8,450) have been expedited via direct wire transfer this morning.\n\nWe have updated your departure status to effective immediately with full honorable separation standing. We sincerely thank you for your contributions and wish you a restful vacation.\n\nWarmly,\nJessica Vance\nVP of People & Culture",
        "swipe_text": "READ COMMENTS FOR PART 2"
    }
]

def render_slide(slide_data, index):
    html = HTML_TEMPLATE
    html = html.replace("__CATEGORY__", slide_data["category"])
    html = html.replace("__SLIDE_NUM__", slide_data["slide_num"])
    html = html.replace("__INITIALS__", slide_data["initials"])
    html = html.replace("__AVATAR_BG1__", slide_data["avatar_bg1"])
    html = html.replace("__AVATAR_BG2__", slide_data["avatar_bg2"])
    html = html.replace("__SENDER_NAME__", slide_data["sender_name"])
    html = html.replace("__TIMESTAMP__", slide_data["timestamp"])
    html = html.replace("__RECIPIENT__", slide_data["recipient"])
    
    if slide_data["cc"] != "None":
        cc_html = f'<div class="cc-line">Cc: <span>{slide_data["cc"]}</span></div>'
    else:
        cc_html = ''
    html = html.replace("__CC_HTML__", cc_html)
    
    html = html.replace("__SUBJECT__", slide_data["subject"])
    html = html.replace("__BODY__", slide_data["body"])
    html = html.replace("__SWIPE_TEXT__", slide_data["swipe_text"])

    tmp_html = f"/tmp/email_slide_{index}.html"
    out_png = str(OUT_DIR / f"email_drama_poc_slide{index}.png")

    with open(tmp_html, "w", encoding="utf-8") as f:
        f.write(html)

    cmd = [
        "google-chrome",
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        f"--window-size=1080,1920",
        f"--screenshot={out_png}",
        f"file://{tmp_html}"
    ]
    subprocess.run(cmd, check=True)
    print(f"✅ Rendered slide {index}: {out_png}")
    return out_png

def main():
    print("🚀 Generating Email Drama Proof-of-Concept Slides...")
    rendered = []
    for i, slide in enumerate(SLIDES, start=1):
        png = render_slide(slide, i)
        rendered.append(png)

    # Now create a side-by-side comparison collage
    from PIL import Image
    imgs = [Image.open(p) for p in rendered]
    
    # Scale down to 540x960 for the 3-panel collage
    thumb_w, thumb_h = 540, 960
    resized = [img.resize((thumb_w, thumb_h), Image.Resampling.LANCZOS) for img in imgs]

    collage = Image.new("RGB", (thumb_w * 3 + 40, thumb_h + 40), color=(15, 15, 18))
    for i, img in enumerate(resized):
        x = 20 + i * thumb_w
        collage.paste(img, (x, 20))

    collage_path = str(OUT_DIR / "email_drama_poc_triptych.png")
    collage.save(collage_path)
    print(f"✅ Generated 3-panel triptych: {collage_path}")

if __name__ == "__main__":
    main()
