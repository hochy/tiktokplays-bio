const puppeteer = require("puppeteer-core");
const fs = require("fs");
const path = require("path");

async function uploadPrivateVideo(ytPage, videoPath, title, description) {
  console.log(`\n=== Uploading Private Test Video: ${title} ===`);
  await ytPage.bringToFront();

  // 1. Close any existing modals
  await ytPage.evaluate(() => {
    const closeButtons = Array.from(document.querySelectorAll("#close-button, [aria-label='Close']"));
    for (const btn of closeButtons) {
      if (btn.offsetParent !== null) btn.click();
    }
  }).catch(() => {});
  await new Promise(r => setTimeout(r, 1500));

  // 2. Click Create button
  await ytPage.waitForSelector("button[aria-label='Create'], ytcp-button.ytcpAppHeaderCreateIcon", { timeout: 15000 });
  await ytPage.click("button[aria-label='Create'], ytcp-button.ytcpAppHeaderCreateIcon");
  await new Promise(r => setTimeout(r, 1000));

  // 3. Click Upload videos
  await ytPage.waitForSelector("tp-yt-paper-item#text-item-0", { timeout: 10000 });
  await ytPage.evaluate(() => {
    const item = document.querySelector("tp-yt-paper-item#text-item-0");
    if (item) item.click();
  });
  await new Promise(r => setTimeout(r, 2000));

  // 4. Upload file
  await ytPage.waitForSelector("input[type='file']", { timeout: 15000 });
  const fileInput = await ytPage.$("input[type='file']");
  await fileInput.uploadFile(videoPath);
  await new Promise(r => setTimeout(r, 7000));

  // 5. Fill Title & Description
  await ytPage.waitForSelector("#title-textarea #textbox", { timeout: 30000 });
  await ytPage.evaluate((t, d) => {
    const titleBox = document.querySelector("#title-textarea #textbox");
    if (titleBox) {
      titleBox.innerText = t;
      titleBox.dispatchEvent(new InputEvent("input", { bubbles: true }));
    }
    const descBox = document.querySelector("#description-textarea #textbox");
    if (descBox) {
      descBox.innerText = d;
      descBox.dispatchEvent(new InputEvent("input", { bubbles: true }));
    }
  }, title, description);
  await new Promise(r => setTimeout(r, 1000));

  // 6. Select "Not made for kids"
  await ytPage.evaluate(() => {
    const radio = document.querySelector("tp-yt-paper-radio-button[name='VIDEO_MADE_FOR_KIDS_NOT_MFK']") ||
                  document.querySelector("#not-made-for-kids");
    if (radio) radio.click();
  });
  await new Promise(r => setTimeout(r, 1000));

  let videoUrl = await ytPage.evaluate(() => {
    const a = document.querySelector("a[href*='youtu.be/'], a[href*='youtube.com/shorts/'], a[href*='youtube.com/watch']");
    return a ? a.href : null;
  });

  // 7. Next x 3 -> Visibility
  for (let i = 0; i < 3; i++) {
    await ytPage.evaluate(() => {
      const btn = document.querySelector("#next-button button, ytcp-button#next-button");
      if (btn) btn.click();
    });
    await new Promise(r => setTimeout(r, 1500));
  }

  // 8. Select PRIVATE visibility
  await ytPage.evaluate(() => {
    const privRadio = document.querySelector("tp-yt-paper-radio-button[name='PRIVATE']") ||
                      document.querySelector("#private-radio-button");
    if (privRadio) privRadio.click();
  });
  await new Promise(r => setTimeout(r, 1000));

  if (!videoUrl) {
    videoUrl = await ytPage.evaluate(() => {
      const a = document.querySelector("a[href*='youtu.be/'], a[href*='youtube.com/shorts/'], a[href*='youtube.com/watch']");
      return a ? a.href : null;
    });
  }

  // 9. Click Save (#done-button)
  await ytPage.evaluate(() => {
    const btn = document.querySelector("#done-button button, ytcp-button#done-button button, #done-button");
    if (btn) btn.click();
  });
  await new Promise(r => setTimeout(r, 4000));

  // 10. Close completion dialog
  await ytPage.evaluate(() => {
    const closeBtn = document.querySelector("ytcp-uploads-still-processing-dialog #close-button") ||
                     document.querySelector("ytcp-video-share-dialog #close-button") ||
                     document.querySelector("#close-button button") ||
                     Array.from(document.querySelectorAll("button, ytcp-button")).find(b => b.innerText?.trim() === "Close");
    if (closeBtn) closeBtn.click();
  });
  await new Promise(r => setTimeout(r, 2500));

  console.log(`✅ Saved Private Video: ${title} -> ${videoUrl}`);
  return videoUrl;
}

(async () => {
  const portPath = path.join(process.env.HOME, ".config/google-chrome/DevToolsActivePort");
  const [port, rawPath] = fs.readFileSync(portPath, "utf8").trim().split("\n");
  const browser = await puppeteer.connect({ browserWSEndpoint: `ws://127.0.0.1:${port}${rawPath}`, defaultViewport: null });

  try {
    const pages = await browser.pages();
    let ytPage = pages.find(p => p.url().includes("studio.youtube.com"));
    if (!ytPage) {
      ytPage = await browser.newPage();
      await ytPage.goto("https://studio.youtube.com/channel/UCv4BlsOm9sXI2W4CzvXqoOw/videos/upload", { waitUntil: "domcontentloaded" });
      await new Promise(r => setTimeout(r, 4000));
    }

    const dir = "/home/jeremy/PhoneShare/text_song_test";
    const tests = [
      { file: path.join(dir, "test_suno.mp4"), title: "[TEST 2 - SUNO v2] Backyard BBQ Text Song (1:28)" },
      { file: path.join(dir, "test_lyria.mp4"), title: "[TEST 3 - GOOGLE LYRIA 3] Backyard BBQ Text Song" },
      { file: path.join(dir, "test_elevenlabs.mp4"), title: "[TEST 4 - ELEVENLABS v1] Backyard BBQ Balance" },
      { file: path.join(dir, "test_elevenlabs_v2.mp4"), title: "[TEST 5 - ELEVENLABS v2] Pay By Noon" }
    ];

    for (const t of tests) {
      if (fs.existsSync(t.file)) {
        await uploadPrivateVideo(ytPage, t.file, t.title, "Private comparison test for Text-to-Song channel concept.");
      }
    }
  } finally {
    await browser.disconnect();
  }
})();
