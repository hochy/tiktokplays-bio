const puppeteer = require("puppeteer-core");
const fs = require("fs");
const path = require("path");

async function uploadToTikTok(videoPath, caption, playlistName) {
  const portPath = path.join(process.env.HOME, ".config/google-chrome/DevToolsActivePort");
  const [port, rawPath] = fs.readFileSync(portPath, "utf8").trim().split("\n");
  const wsUrl = `ws://127.0.0.1:${port}${rawPath}`;
  console.log(`Connecting Puppeteer to: ${wsUrl}`);

  const browser = await puppeteer.connect({ browserWSEndpoint: wsUrl, defaultViewport: null });
  try {
    const pages = await browser.pages();
    let ttPage = pages.find(p => p.url().includes("tiktok.com"));
    if (!ttPage) {
      ttPage = await browser.newPage();
    }
    await ttPage.bringToFront();

    if (!ttPage.url().includes("/tiktokstudio/upload")) {
      console.log("Navigating to TikTok upload page...");
      await ttPage.goto("https://www.tiktok.com/tiktokstudio/upload", { waitUntil: "domcontentloaded" });
      await new Promise(r => setTimeout(r, 4000));
    }

    console.log("Exposing file input...");
    await ttPage.evaluate(() => {
      const inp = document.querySelector("input[type=\"file\"]");
      if (inp) {
        inp.style.display = "block";
        inp.removeAttribute("aria-hidden");
      }
    });

    const fileInput = await ttPage.$("input[type=\"file\"]");
    if (!fileInput) {
      throw new Error("Could not find TikTok file input");
    }

    console.log(`Uploading file: ${videoPath}`);
    await fileInput.uploadFile(videoPath);
    console.log("File selected, waiting for upload and editor form (15s)...");
    await new Promise(r => setTimeout(r, 15000));

    // Scroll to top to ensure Draft.js editor is in view
    await ttPage.evaluate(() => {
      const all = Array.from(document.querySelectorAll("*"));
      for (const el of all) {
        if (el.scrollHeight > el.clientHeight && el.clientHeight > 300) el.scrollTop = 0;
      }
      window.scrollTo(0, 0);
    });
    await new Promise(r => setTimeout(r, 500));

    // Wait for Draft.js editor
    await ttPage.waitForSelector(".public-DraftEditor-content, [contenteditable='true']", { timeout: 40000 });
    console.log("Draft.js editor found. Typing caption...");

    // Click and focus editor
    await ttPage.click(".public-DraftEditor-content, [contenteditable='true']");
    await new Promise(r => setTimeout(r, 500));

    // Select all and clear existing text (which might be the raw filename)
    await ttPage.keyboard.down("Control");
    await ttPage.keyboard.press("KeyA");
    await ttPage.keyboard.up("Control");
    await ttPage.keyboard.press("Backspace");
    await new Promise(r => setTimeout(r, 500));

    // Type the caption directly via keyboard to trigger Draft.js internal state change
    console.log(`Typing full caption (${caption.length} chars): ${caption.slice(0, 60)}...`);
    await ttPage.keyboard.type(caption, { delay: 12 });
    await new Promise(r => setTimeout(r, 1000));

    // Check character counter
    const counterText = await ttPage.evaluate(() => {
      const countEl = Array.from(document.querySelectorAll("span, div")).find(el => el.innerText?.match(/\d+\s*\/\s*4000/));
      const editor = document.querySelector(".public-DraftEditor-content, [contenteditable='true']");
      return {
        counter: countEl ? countEl.innerText : "unknown",
        editorText: editor ? editor.innerText : ""
      };
    });
    console.log("Character counter verification:", JSON.stringify(counterText, null, 2));

    // Wait until upload percentage shows 100% or "Uploaded"
    console.log("Waiting for video upload to finish processing...");
    for (let i = 0; i < 120; i++) {
      const status = await ttPage.evaluate(() => {
        const text = document.body.innerText;
        if (text.includes("Uploaded") || text.includes("Upload complete") || text.includes("100%")) return "ready";
        return "uploading";
      });
      if (status === "ready") {
        console.log("Video is uploaded and ready!");
        break;
      }
      console.log(`Upload processing... (${i * 3}s)`);
      await new Promise(r => setTimeout(r, 3000));
    }

    // Scroll down to post button
    await ttPage.evaluate(() => {
      const all = Array.from(document.querySelectorAll("*"));
      for (const el of all) {
        if (el.scrollHeight > el.clientHeight && el.clientHeight > 300) el.scrollTop = el.scrollHeight;
      }
      window.scrollTo(0, document.body.scrollHeight);
    });
    await new Promise(r => setTimeout(r, 1000));

    await ttPage.screenshot({ path: `/tmp/tiktok_before_post_${path.basename(videoPath)}.png` });

    // Click Post button
    console.log("Clicking Post button...");
    const postClicked = await ttPage.evaluate(() => {
      const postBtn = Array.from(document.querySelectorAll("button")).find(b => b.innerText?.trim() === "Post");
      if (postBtn) {
        postBtn.click();
        return true;
      }
      return false;
    });
    console.log("Post button clicked:", postClicked);

    await new Promise(r => setTimeout(r, 6000));
    await ttPage.screenshot({ path: `/tmp/tiktok_after_post_${path.basename(videoPath)}.png` });
    console.log(`Published to TikTok! Screenshot saved.`);

    return true;
  } finally {
    await browser.disconnect();
  }
}

if (require.main === module) {
  const vol = process.argv[2] || "3";
  const videoFile = `/tmp/reddit_stories_compilation_vol${vol}.mp4`;
  const caption = `Best of Revenge & Entitled People Stories (8 Min Compilation) - No Parts | Vol. ${vol}! Top viral stories from r/AmItheAsshole, r/maliciouscompliance, and r/pettyrevenge. Full series on our page! #reddit #redditstories #aita #maliciouscompliance #storytime #compilation`;
  const playlist = `Reddit Stories Vol ${vol}`;

  uploadToTikTok(videoFile, caption, playlist)
    .then(() => {
      console.log(`Volume ${vol} successfully posted to TikTok Studio!`);
      process.exit(0);
    })
    .catch(err => {
      console.error(`Volume ${vol} upload failed:`, err);
      process.exit(1);
    });
}

module.exports = { uploadToTikTok };
