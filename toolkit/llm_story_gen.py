#!/usr/bin/env python3
"""
Headless Story Generator for Autonomous Multi-Channel Pipeline.
Uses local CLI tools in fallback order (zero extra API cost):
  1. claude -p (if OAuth session is active)
  2. agy -p --disable-slash-commands
  3. codex exec

Generates schema-validated JSON for:
  - reddit_short     (@tiktokplaygames)
  - email_drama      (@fourlights_main)
  - texts_after_dark (@fourlights_main)
  - suno_song        (@fourlights_main)
"""

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

VOICES_MALE = ["en-US-BrianNeural", "en-US-ChristopherNeural", "en-US-GuyNeural"]
VOICES_FEMALE = ["en-US-AriaNeural", "en-US-EmmaNeural", "en-US-JennyNeural"]
SUBREDDITS = ["r/maliciouscompliance", "r/pettyrevenge", "r/entitledpeople", "r/tifu", "r/prorevenge"]


def _extract_json(raw: str):
    """Extract first valid JSON object or array from LLM output."""
    text = raw.strip()
    # Strip markdown fences if present
    fenced = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if fenced:
        text = fenced.group(1).strip()

    # Try direct parse
    try:
        return json.loads(text)
    except Exception:
        pass

    # Find first { or [ and matching closing bracket
    for start_ch, end_ch in [("{", "}"), ("[", "]")]:
        s = text.find(start_ch)
        e = text.rfind(end_ch)
        if s != -1 and e > s:
            try:
                return json.loads(text[s : e + 1])
            except Exception:
                pass
    raise ValueError(f"Could not parse JSON from LLM output:\n{raw[:500]}")


_DISABLED_BACKENDS = set()


def call_local_llm(prompt: str, timeout: int = 120):
    """Invoke available local headless CLI and return parsed JSON."""
    env = os.environ.copy()
    env["PATH"] = f"{Path.home()}/.local/bin:/usr/local/bin:/usr/bin:/bin:" + env.get("PATH", "")

    backends = []
    if "claude" not in _DISABLED_BACKENDS and shutil.which("claude", path=env["PATH"]):
        backends.append(("claude", ["claude", "-p", prompt, "--output-format", "text"]))
    if "agy" not in _DISABLED_BACKENDS and shutil.which("agy", path=env["PATH"]):
        backends.append(("agy", ["agy", "-p", prompt, "--disable-slash-commands", "--effort", "low"]))
    if "codex" not in _DISABLED_BACKENDS and shutil.which("codex", path=env["PATH"]):
        backends.append(("codex", ["codex", "exec", "--skip-git-repo-check", prompt]))

    last_err = None
    for name, cmd in backends:
        try:
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=timeout,
                env=env,
                cwd="/tmp",
            )
            combined = (proc.stdout or "") + "\n" + (proc.stderr or "")
            if "Failed to authenticate" in combined or "OAuth session expired" in combined:
                _DISABLED_BACKENDS.add(name)
                last_err = f"{name} auth expired (disabled for remainder of run)"
                continue
            if proc.returncode != 0:
                last_err = f"{name} failed (rc={proc.returncode}): {combined[:240]}"
                continue
            parsed = _extract_json(proc.stdout)
            return parsed
        except Exception as e:
            last_err = f"{name} exception: {e}"
            continue

    raise RuntimeError(f"All local LLM CLI backends failed. Last error: {last_err}")


def _avoid_clause(used_titles: list[str]) -> str:
    if not used_titles:
        return ""
    sample = used_titles[-80:]
    bullet = "\n".join(f"- {t}" for t in sample)
    return f"\nDO NOT repeat or closely imitate any of these previously used topics/titles:\n{bullet}\n"


def generate_reddit_shorts(count: int, start_num: int, used_titles: list[str]) -> list[dict]:
    """Generate `count` unique viral Reddit stories (each ~155-185 words, ~60-68s spoken)."""
    prompt = f"""You are a viral short-form scriptwriter for a high-retention Reddit story channel.
Generate exactly {count} ORIGINAL, gripping, satisfying Reddit stories as a JSON array.
{_avoid_clause(used_titles)}
Requirements for EACH story:
- Rotate across subreddits: r/maliciouscompliance, r/pettyrevenge, r/entitledpeople, r/tifu, r/prorevenge.
- "title": Punchy 14-24 word hook that immediately states the outrageous demand/situation and teases the karma/payoff.
- "body": 150 to 180 words of tight, vivid first-person storytelling (this hits the 60-68 second Creator Rewards sweet spot when read aloud). No markdown, no emojis, no profanity that triggers TikTok content flags, no "edit:" or "TL;DR". Write numbers naturally as words where appropriate for TTS clarity.
- "author": Realistic Reddit username like "u/SomeCleverHandle".
- "time_str": e.g. "5 hr. ago".
- "upvotes": e.g. "42.3k".
- "comments": e.g. "2.4k".
- "tags": Array of 5 hashtags starting with "#shorts", "#reddit", plus 3 niche tags (e.g. "#maliciouscompliance", "#instantkarma", "#workplacedrama").

Return ONLY a valid JSON array of {count} objects with keys:
subreddit, author, time_str, upvotes, comments, title, body, tags."""

    data = call_local_llm(prompt, timeout=180)
    if isinstance(data, dict) and "stories" in data:
        data = data["stories"]
    if not isinstance(data, list) or len(data) < count:
        raise ValueError(f"Expected {count} reddit stories, got {type(data)} len={len(data) if isinstance(data, list) else 0}")

    results = []
    all_voices = VOICES_MALE + VOICES_FEMALE
    for i, item in enumerate(data[:count]):
        num = start_num + i
        voice = all_voices[num % len(all_voices)]
        tags = item.get("tags") or ["#shorts", "#reddit", "#instantkarma", "#storytime", "#drama"]
        if "#shorts" not in tags:
            tags = ["#shorts"] + tags
        results.append({
            "id": f"short_{num}",
            "subreddit": item.get("subreddit", SUBREDDITS[num % len(SUBREDDITS)]),
            "author": item.get("author", f"u/StoryTeller{num}"),
            "time_str": item.get("time_str", "4 hr. ago"),
            "upvotes": str(item.get("upvotes", "38.4k")),
            "comments": str(item.get("comments", "2.1k")),
            "voice": voice,
            "voice_id": "pNInz6obpgDQGcFmaJgB",
            "title": str(item["title"]).strip(),
            "body": str(item["body"]).strip(),
            "tags": tags[:5],
        })
    return results


def generate_email_drama(story_num: int, day_name: str, used_titles: list[str]) -> dict:
    """Generate 1 Workplace Email Drama episode (3 escalating email slides, >60s total spoken)."""
    prompt = f"""Write 1 viral Workplace Email Drama episode as a single JSON object.
{_avoid_clause(used_titles)}
Structure:
- "title": Short catchy 5-9 word title (no quotes or special filesystem chars).
- "tiktok_caption": Engaging 1-2 sentence hook + "Drop a follow for daily drama at 3 PM" + 5 hashtags (#workplacedrama #corporatelife #corporateemails + 2 niche tags).
- "slides": Array of EXACTLY 3 escalating corporate email objects:
  - Slide 1: Unreasonable boss/VP/HR/exec sends an absurd, arrogant policy or accusation email on {day_name}.
  - Slide 2: Employee replies-all (CC'ing HR/Legal/Executives) with calm, devastating receipts, handbook citations, or compliance proof.
  - Slide 3: CEO/Executive/HR intervenes hours later retracting the policy and humiliating the boss.
- Each slide object MUST have keys:
  - "category": e.g. "WORKPLACE DRAMA • MICROMANAGEMENT" (ALL CAPS, short)
  - "slide_num": "1 / 3", "2 / 3", "3 / 3"
  - "initials": 2-letter sender initials
  - "avatar_bg1": hex color (e.g. "#FF3B30", "#007AFF", "#34C759")
  - "avatar_bg2": hex color (e.g. "#FF9500", "#5856D6", "#30B0C7")
  - "sender_name": Full realistic name
  - "timestamp": e.g. "{day_name} at 9:15 AM"
  - "recipient": e.g. "All Staff <staff@company.com>"
  - "cc": "None" or realistic CC list
  - "subject": Realistic email subject line
  - "body": Concise punchy email body (55-80 words, fits cleanly on a vertical phone screen with \\n\\n paragraphs)
  - "swipe_text": Slide 1 & 2 tease next reply in ALL CAPS; Slide 3 = "FOLLOW FOR DAILY WORKPLACE DRAMA"
  - "voice": Slide 1 = "en-US-GuyNeural", Slide 2 = "en-US-AriaNeural", Slide 3 = "en-US-ChristopherNeural"
  - "speech_text": Natural spoken narration reading a 1-sentence intro + the full email body (70-95 words per slide so total video is 65-80 seconds).

Return ONLY the single valid JSON object."""

    item = call_local_llm(prompt, timeout=150)
    if not isinstance(item, dict) or len(item.get("slides", [])) != 3:
        raise ValueError("Invalid email_drama JSON structure")
    item["id"] = f"email_{story_num}"
    item["hour"] = "15"
    item["min"] = "00"
    # Normalize slide defaults
    default_voices = ["en-US-GuyNeural", "en-US-AriaNeural", "en-US-ChristopherNeural"]
    for idx, sl in enumerate(item["slides"]):
        sl["slide_num"] = f"{idx + 1} / 3"
        sl.setdefault("voice", default_voices[idx])
        sl.setdefault("cc", "None")
    return item


def generate_texts_after_dark(story_num: int, day_name: str, used_titles: list[str]) -> dict:
    """Generate 1 Texts After Dark iMessage drama episode (5 slides, >60s spoken)."""
    prompt = f"""Write 1 viral "Texts After Dark" iMessage drama story as a single JSON object.
{_avoid_clause(used_titles)}
Themes: entitled relatives, awful roommates, nightmare landlords, wedding/bridesmaid drama, shady neighbors, toxic bosses texting on vacation, airline/vacation hijacks, choosing beggars.
Requirements:
- "title": Short catchy 5-9 word title.
- "slug": lowercase_underscore_slug (3-5 words).
- "contact": {{"name": "Name (Relationship)", "initials": "X", "avatar_bg": "#FF9500", "voice": "en-US-EmmaNeural" or "en-US-GuyNeural"}}
- "protagonist": {{"name": "FirstName", "voice": "en-US-AriaNeural" or "en-US-ChristopherNeural"}} (MUST be a DIFFERENT voice from contact!)
- "timestamp_header": e.g. "{day_name} 8:14 PM"
- "tiktok_caption": Punchy hook question + 6 hashtags (#texts #textstory #drama #storytime + 2 niche tags).
- "slides": Array of EXACTLY 5 slide objects, each with "slide_num" (1..5) and "messages" (array of 4-5 messages, total 20-24 messages across the whole story, ~260-320 words total so the video exceeds 65 seconds).
  - Each message is {{"sender": "them" or "me", "text": "..."}}.
  - Escalate smoothly: Slide 1 outrageous demand -> Slide 2 gaslighting/entitlement -> Slide 3 protagonist drops hidden fact/receipt -> Slide 4 antagonist panics -> Slide 5 devastating mic-drop karma ending.

Return ONLY the single valid JSON object."""

    item = call_local_llm(prompt, timeout=150)
    if not isinstance(item, dict) or len(item.get("slides", [])) < 4:
        raise ValueError("Invalid texts_after_dark JSON structure")
    raw_slug = re.sub(r"[^a-z0-9]+", "_", str(item.get("slug") or item["title"]).lower()).strip("_")[:40]
    item["id"] = f"texts_{story_num:02d}_{raw_slug}"
    # Ensure distinct voices
    c_voice = item.get("contact", {}).get("voice", "en-US-EmmaNeural")
    p_voice = item.get("protagonist", {}).get("voice", "en-US-ChristopherNeural")
    if c_voice == p_voice:
        p_voice = "en-US-AriaNeural" if c_voice != "en-US-AriaNeural" else "en-US-ChristopherNeural"
    item.setdefault("contact", {})["voice"] = c_voice
    item.setdefault("protagonist", {})["voice"] = p_voice
    return item


def generate_suno_song(story_num: int, used_titles: list[str]) -> dict:
    """Generate 1 Pop-Punk Text Song story JSON for Suno + text_song_engine.py."""
    prompt = f"""Write 1 hilarious, high-energy 2000s Pop-Punk Text-Message Duel Song story as a single JSON object.
{_avoid_clause(used_titles)}
Premise: Two people arguing over absurd real-life petty drama (HOA fines, stolen work lunch, Venmo requests, neighbor parking, bridesmaid fees, landlord deposit, gym bro, Airbnb fees, etc.) sung as a fast Blink-182 / Sum 41 style duet!
Requirements:
- "title": Catchy 5-8 word title.
- "hook_sub": Short subtitle hook displayed on screen (6-10 words).
- "style": 2000s skate-punk / pop-punk Suno style prompt (under 150 chars, e.g. "driving 2000s pop-punk, crunchy power chords, punchy bassline, sarcastic male vocals, fast 152 BPM, immediate vocals no intro").
- "tiktok_caption": Punchy caption + "#poppunk #textsong #storytime #pettyrevenge #drama".
- "messages": Array of EXACTLY 8 alternating text messages ("them" / "me"), each 10-18 words, rhythmic and punchy so they sing cleanly over a 60-75s pop-punk track, ending in a mic-drop comeback on message 8.

Return ONLY the single valid JSON object."""

    item = call_local_llm(prompt, timeout=150)
    if not isinstance(item, dict) or len(item.get("messages", [])) < 6:
        raise ValueError("Invalid suno_song JSON structure")
    item["id"] = f"story_{story_num}"
    item["style_prompt"] = item.get("style", "driving 2000s pop-punk, crunchy power chords, punchy bassline, male vocals, fast 152 BPM, immediate vocals no intro")
    return item


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "test"
    if mode == "test":
        res = call_local_llm('Return ONLY valid JSON: {"status": "ready"}')
        print("LLM test OK:", res)
    else:
        print("Supported modes: test")
