const puppeteer = require("puppeteer-core");
const fs = require("fs");
const path = require("path");
const { execSync } = require("child_process");
const { captureAudioFromSongPage } = require("./capture_suno_song");

// Parse PROMPTS_BATCH5.md
function loadBatch5Prompts() {
  const content = fs.readFileSync("/home/jeremy/PhoneShare/text_song_test/PROMPTS_BATCH5.md", "utf8");
  const sections = content.split("## STORY_").slice(1);
  const stories = [];
  for (const sec of sections) {
    const num = parseInt(sec.match(/^(\d+):/)[1]);
    const title = sec.match(/^\d+:\s*(.*?)\n/)[1].trim();
    const targetFile = sec.match(/\*\*Target File:\*\*\s*`(.*?)`/)[1].trim();
    const stylePrompt = sec.match(/\*\*Style Prompt:\*\*[\s\S]*?```text\n([\s\S]*?)\n```/)[1].trim();
    const lyrics = sec.match(/\*\*Lyrics:\*\*[\s\S]*?```text\n([\s\S]*?)\n```/)[1].trim();
    stories.push({
      num,
      title,
      targetFile,
      stylePrompt,
      lyrics,
      outputMp3: path.join("/home/jeremy/PhoneShare/text_song_test", targetFile)
    });
  }
  return stories;
}

async function generateAndCaptureStory(story, sunoPage, browser) {
  console.log(`\n======================================================`);
  console.log(`🎵 Processing Story ${story.num}: ${story.title}`);
  console.log(`   Target MP3: ${story.outputMp3}`);
  console.log(`======================================================`);

  const storiesDir = "/home/jeremy/Documents/antigravity/keen-rutherford/stories/text_songs";
  const storyJson = fs.readdirSync(storiesDir).find(f => f.startsWith(`story_${story.num}_`) && f.endsWith(".json"));
  const jsonPath = storyJson ? path.join(storiesDir, storyJson) : null;

  if (fs.existsSync(story.outputMp3)) {
    console.log(`⏩ Audio already exists at ${story.outputMp3}.`);
    if (jsonPath) {
      const data = JSON.parse(fs.readFileSync(jsonPath, "utf8"));
      if (!fs.existsSync(data.output_file)) {
        console.log(`Rendering final video for ${jsonPath}...`);
        execSync(`/home/jeremy/Documents/antigravity/keen-rutherford/toolkit/venv/bin/python3 -c "import sys; sys.path.insert(0, '/home/jeremy/Documents/antigravity/keen-rutherford/toolkit'); from text_song_engine import render_story_from_json; render_story_from_json('${jsonPath}')"`, { stdio: "inherit" });
      } else {
        console.log(`⏩ Video already exists at ${data.output_file}.`);
      }
    }
    return true;
  }

  await sunoPage.bringToFront();

  if (!sunoPage.url().includes("/create")) {
    console.log("Navigating to Suno create page...");
    await sunoPage.goto("https://suno.com/create?wid=default", { waitUntil: "networkidle2" });
    await new Promise(r => setTimeout(r, 2000));
  }

  // Close any lingering modal dialogs
  await sunoPage.keyboard.press("Escape");
  await new Promise(r => setTimeout(r, 500));

  // 1. Insert Lyrics into contenteditable
  console.log("Entering lyrics...");
  await sunoPage.waitForSelector(".lyrics-editor-content", { timeout: 10000 });
  const editor = await sunoPage.$(".lyrics-editor-content");
  if (!editor) throw new Error("Lyrics editor not found");
  await editor.click();
  await sunoPage.keyboard.down("Control");
  await sunoPage.keyboard.press("KeyA");
  await sunoPage.keyboard.up("Control");
  await sunoPage.keyboard.press("Backspace");
  await new Promise(r => setTimeout(r, 300));

  await sunoPage.evaluate((text) => {
    const el = document.querySelector(".lyrics-editor-content");
    el.focus();
    document.execCommand("insertText", false, text);
  }, story.lyrics);

  await new Promise(r => setTimeout(r, 600));

  // 2. Set Style Prompt
  console.log("Entering style prompt...");
  await sunoPage.evaluate((s) => {
    const tas = document.querySelectorAll("textarea");
    if (tas[1]) {
      tas[1].focus();
      tas[1].select();
      document.execCommand("insertText", false, s);
    }
  }, story.stylePrompt);

  await new Promise(r => setTimeout(r, 1000));

  // 3. Record top song ID before creation so we know when the new one arrives
  const topSongBefore = await sunoPage.evaluate(() => {
    const link = document.querySelector("a[href*=\"/song/\"]");
    return link ? link.href : null;
  });

  // 4. Click Create
  console.log("Clicking Create...");
  const createBtnBox = await sunoPage.evaluate(() => {
    const btn = Array.from(document.querySelectorAll("button")).find(b => b.innerText && b.innerText.includes("Create") && (b.getAttribute("aria-label") === "Create song" || b.classList.contains("e1kpuyy80")));
    if (!btn) return { ok: false, reason: "No Create button" };
    if (btn.disabled || btn.getAttribute("aria-disabled") === "true") {
      return { ok: false, reason: "Create button disabled (check credits or inputs)" };
    }
    const r = btn.getBoundingClientRect();
    return { ok: true, x: r.x + r.width / 2, y: r.y + r.height / 2 };
  });

  if (!createBtnBox.ok) {
    throw new Error(`Create failed: ${createBtnBox.reason}`);
  }

  await sunoPage.mouse.click(createBtnBox.x, createBtnBox.y);
  await new Promise(r => setTimeout(r, 1500));

  // 5. Wait for generation to finish and new song link to appear
  console.log("Waiting for Suno generation to complete (~35s)...");
  let newSongUrl = null;
  for (let poll = 0; poll < 35; poll++) {
    await new Promise(r => setTimeout(r, 4000));

    // Check for error toasts/alerts
    const errorNotice = await sunoPage.evaluate(() => {
      const alerts = Array.from(document.querySelectorAll("[role=\"alert\"], .toast, [class*=\"toast\"], [class*=\"error\"]")).map(el => el.innerText).filter(Boolean);
      return alerts.find(t => t.toLowerCase().includes("moderation") || t.toLowerCase().includes("credit") || t.toLowerCase().includes("failed"));
    });
    if (errorNotice) {
      throw new Error(`Suno rejected prompt: ${errorNotice}`);
    }
    const topSongs = await sunoPage.evaluate(() => {
      const links = Array.from(document.querySelectorAll("a[href*=\"/song/\"]")).map(a => a.href);
      return links.slice(0, 3);
    });

    if (topSongs.length > 0 && topSongs[0] !== topSongBefore) {
      const isReady = await sunoPage.evaluate(() => {
        const rows = document.querySelectorAll("a[href*=\"/song/\"]");
        if (rows.length === 0) return false;
        const firstRow = rows[0].closest("div");
        return !firstRow?.querySelector(".animate-spin");
      });

      if (isReady) {
        newSongUrl = topSongs[0];
        console.log(`✅ Generation finished! Song URL: ${newSongUrl}`);
        break;
      }
    }
  }

  if (!newSongUrl) {
    throw new Error("Timed out waiting for Suno generation to complete");
  }

  // 6. Capture audio using captureAudioFromSongPage (allow 25s for Suno backend CDN transcoding)
  console.log(`Waiting 25s for Suno audio stream stabilization...`);
  await new Promise(r => setTimeout(r, 25000));
  console.log(`Capturing audio to ${story.outputMp3}...`);
  await captureAudioFromSongPage(newSongUrl, story.outputMp3);

  // 7. Render final video using python text_song_engine
  if (jsonPath) {
    console.log(`Rendering final video for ${jsonPath}...`);
    execSync(`/home/jeremy/Documents/antigravity/keen-rutherford/toolkit/venv/bin/python3 -c "import sys; sys.path.insert(0, '/home/jeremy/Documents/antigravity/keen-rutherford/toolkit'); from text_song_engine import render_story_from_json; render_story_from_json('${jsonPath}')"`, { stdio: "inherit" });
    console.log(`🎉 Story ${story.num} fully completed!`);
  }

  return true;
}

async function runBatch5(startFrom = 49, endAt = 62) {
  const stories = loadBatch5Prompts();
  console.log(`Loaded ${stories.length} stories from PROMPTS_BATCH5.md`);

  const browser = await puppeteer.connect({ browserURL: "http://127.0.0.1:9222", defaultViewport: null });
  const pages = await browser.pages();
  let sunoPage = pages.find(p => p.url().includes("suno.com"));
  if (!sunoPage) {
    console.log("Suno tab not found in Chrome. Opening new tab...");
    sunoPage = await browser.newPage();
    await sunoPage.goto("https://suno.com/create?wid=default", { waitUntil: "domcontentloaded", timeout: 30000 });
    await new Promise(r => setTimeout(r, 4000));
  }

  let consecutiveErrors = 0;
  for (const story of stories) {
    if (story.num < startFrom || story.num > endAt) continue;
    try {
      await generateAndCaptureStory(story, sunoPage, browser);
      consecutiveErrors = 0;
      await new Promise(r => setTimeout(r, 4000));
    } catch (err) {
      console.error(`❌ Error on Story ${story.num}:`, err.message);
      consecutiveErrors++;
      if (err.message.includes("check credits") || consecutiveErrors >= 2) {
        console.log("Daily credits limit reached or consecutive timeouts. Stopping batch.");
        break;
      }
    }
  }

  await browser.disconnect();
}

if (require.main === module) {
  const start = parseInt(process.argv[2]) || 49;
  const end = parseInt(process.argv[3]) || 62;
  runBatch5(start, end).catch(console.error);
}

module.exports = { runBatch5, generateAndCaptureStory };
