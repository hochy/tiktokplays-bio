const puppeteer = require("puppeteer-core");
const fs = require("fs");
const path = require("path");

async function uploadCompilation(videoPath, thumbPath, title, description) {
  const portPath = path.join(process.env.HOME, ".config/google-chrome/DevToolsActivePort");
  const [port, rawPath] = fs.readFileSync(portPath, "utf8").trim().split("\n");
  const wsUrl = `ws://127.0.0.1:${port}${rawPath}`;
  console.log(`Connecting Puppeteer to: ${wsUrl}`);
  
  const browser = await puppeteer.connect({ browserWSEndpoint: wsUrl, defaultViewport: null });
  try {
    const pages = await browser.pages();
    let ytPage = pages.find(p => p.url().includes("studio.youtube.com"));
    if (!ytPage) {
      ytPage = await browser.newPage();
      await ytPage.goto("https://studio.youtube.com/channel/UCv4BlsOm9sXI2W4CzvXqoOw/videos/upload", { waitUntil: "domcontentloaded" });
    }
    await ytPage.bringToFront();
    console.log("Current page URL:", ytPage.url());
    await new Promise(r => setTimeout(r, 2500));

    // Close any existing modal dialog (like still-processing dialog)
    try {
      await ytPage.evaluate(() => {
        const closeBtn = document.querySelector("ytcp-uploads-still-processing-dialog #close-button") ||
                         Array.from(document.querySelectorAll("button, ytcp-button")).find(b => b.innerText?.trim() === "Close");
        if (closeBtn) closeBtn.click();
      });
    } catch (e) {
      console.log("Initial modal close check skipped:", e.message);
    }
    await new Promise(r => setTimeout(r, 1500));

    // Check if upload file picker is already open
    let filePicker = await ytPage.$("ytcp-uploads-file-picker input[type='file']");
    if (!filePicker) {
      console.log("Clicking Create button...");
      await ytPage.waitForSelector("button[aria-label='Create'], ytcp-button.ytcpAppHeaderCreateIcon", { timeout: 10000 });
      await ytPage.click("button[aria-label='Create'], ytcp-button.ytcpAppHeaderCreateIcon");
      await new Promise(r => setTimeout(r, 1000));
      
      console.log("Clicking Upload videos menu item...");
      await ytPage.waitForSelector("tp-yt-paper-item#text-item-0", { timeout: 10000 });
      await ytPage.evaluate(() => {
        const item = document.querySelector("tp-yt-paper-item#text-item-0");
        if (item) item.click();
      });
      await new Promise(r => setTimeout(r, 2000));
    }

    console.log("Waiting for file input...");
    // Find file input inside upload dialog
    await ytPage.waitForSelector("ytcp-uploads-file-picker input[type='file'], #select-files-button", { timeout: 15000 });
    
    // In YouTube Studio, the file input has display:none, expose it if needed
    await ytPage.evaluate(() => {
      const inp = document.querySelector("ytcp-uploads-file-picker input[type='file']") || document.querySelector("input[type='file']");
      if (inp) {
        inp.style.display = "block";
        inp.removeAttribute("aria-hidden");
      }
    });

    const fileInput = await ytPage.$("ytcp-uploads-file-picker input[type='file'], input[type='file']");
    if (!fileInput) {
      throw new Error("Could not find file input element");
    }

    console.log(`Uploading video file: ${videoPath}`);
    await fileInput.uploadFile(videoPath);
    console.log("Video file selected, waiting for metadata form to load...");

    // Wait for title input to appear (indicates processing started)
    await ytPage.waitForSelector("#title-textarea #textbox", { timeout: 30000 });
    await new Promise(r => setTimeout(r, 3000));

    console.log("Setting Title...");
    await ytPage.evaluate((t) => {
      const el = document.querySelector("#title-textarea #textbox");
      el.innerText = t;
      el.dispatchEvent(new InputEvent("input", { bubbles: true }));
      el.dispatchEvent(new Event("change", { bubbles: true }));
    }, title);
    await new Promise(r => setTimeout(r, 1000));

    console.log("Setting Description...");
    await ytPage.evaluate((d) => {
      const el = document.querySelector("#description-textarea #textbox");
      el.innerText = d;
      el.dispatchEvent(new InputEvent("input", { bubbles: true }));
      el.dispatchEvent(new Event("change", { bubbles: true }));
    }, description);
    await new Promise(r => setTimeout(r, 1000));

    if (thumbPath && fs.existsSync(thumbPath)) {
      console.log(`Uploading thumbnail: ${thumbPath}`);
      await ytPage.evaluate(() => {
        const thumbInput = document.querySelector("#file-loader");
        if (thumbInput) {
          thumbInput.style.display = "block";
          thumbInput.removeAttribute("aria-hidden");
        }
      });
      const thumbInput = await ytPage.$("#file-loader");
      if (thumbInput) {
        await thumbInput.uploadFile(thumbPath);
        console.log("Thumbnail uploaded successfully!");
      } else {
        console.log("Could not find #file-loader for thumbnail.");
      }
      await new Promise(r => setTimeout(r, 2000));
    }

    console.log("Setting 'Not made for kids'...");
    await ytPage.evaluate(() => {
      const radio = document.querySelector("tp-yt-paper-radio-button[name='VIDEO_MADE_FOR_KIDS_NOT_MFK']") ||
                    document.querySelector("#not-made-for-kids");
      if (radio) radio.click();
    });
    await new Promise(r => setTimeout(r, 1000));

    // Get video link if visible
    let videoUrl = await ytPage.evaluate(() => {
      const a = document.querySelector(".ytcp-video-info a.ytcp-video-info");
      return a ? a.href : null;
    });
    console.log("Video URL detected so far:", videoUrl);

    // Step 2: Video elements
    console.log("Clicking Next to Elements...");
    await ytPage.evaluate(() => {
      const btn = document.querySelector("#next-button");
      if (btn) btn.click();
    });
    await new Promise(r => setTimeout(r, 2000));

    // Step 3: Checks
    console.log("Clicking Next to Checks...");
    await ytPage.evaluate(() => {
      const btn = document.querySelector("#next-button");
      if (btn) btn.click();
    });
    await new Promise(r => setTimeout(r, 2000));

    // Step 4: Visibility
    console.log("Clicking Next to Visibility...");
    await ytPage.evaluate(() => {
      const btn = document.querySelector("#next-button");
      if (btn) btn.click();
    });
    await new Promise(r => setTimeout(r, 2000));

    console.log("Selecting Public visibility...");
    await ytPage.evaluate(() => {
      const pubRadio = document.querySelector("tp-yt-paper-radio-button[name='PUBLIC']") ||
                       document.querySelector("#first-container tp-yt-paper-radio-button[name='PUBLIC']") ||
                       document.querySelector("#public-radio-button");
      if (pubRadio) pubRadio.click();
    });
    await new Promise(r => setTimeout(r, 1000));

    // Extract video URL again
    if (!videoUrl) {
      videoUrl = await ytPage.evaluate(() => {
        const a = document.querySelector(".ytcp-video-info a");
        return a ? a.href : null;
      });
    }
    console.log("Final Video URL:", videoUrl);

    // Click Publish / Done
    console.log("Clicking Publish / Done button...");
    await ytPage.screenshot({ path: "/tmp/yt_before_publish.png" });
    await ytPage.evaluate(() => {
      const btn = document.querySelector("#done-button");
      if (btn) btn.click();
    });
    await new Promise(r => setTimeout(r, 4000));

    // Handle "Publish anyway" warning if present
    await ytPage.evaluate(() => {
      const btns = Array.from(document.querySelectorAll("button, ytcp-button"));
      const btn = btns.find(b => b.innerText?.includes("Publish anyway"));
      if (btn) btn.click();
    });
    await new Promise(r => setTimeout(r, 4000));

    await ytPage.screenshot({ path: "/tmp/yt_after_publish.png" });
    console.log("Published! Screenshot saved to /tmp/yt_after_publish.png");

    // Close any post-publish dialog ("Video processing" or "Video published")
    await ytPage.evaluate(() => {
      const closeBtn = document.querySelector("ytcp-uploads-still-processing-dialog #close-button") ||
                       document.querySelector("ytcp-video-share-dialog #close-button") ||
                       document.querySelector("ytcp-uploads-dialog #close-button") ||
                       Array.from(document.querySelectorAll("button, ytcp-button")).find(b => b.innerText?.trim() === "Close");
      if (closeBtn) closeBtn.click();
    });
    await new Promise(r => setTimeout(r, 2000));

    return videoUrl;
  } finally {
    await browser.disconnect();
  }
}

if (require.main === module) {
  const vol = process.argv[2] || "3";
  let videoPath = `/home/jeremy/PhoneShare/youtube_compilations/reddit_stories_compilation_vol${vol}.mp4`;
  if (!fs.existsSync(videoPath)) videoPath = `/tmp/reddit_stories_compilation_vol${vol}.mp4`;
  let thumbPath = `/home/jeremy/PhoneShare/youtube_compilations/thumbnail_vol${vol}.png`;
  if (!fs.existsSync(thumbPath)) thumbPath = `/tmp/thumbnail_vol${vol}.png`;
  const metaFile = `/home/jeremy/PhoneShare/youtube_compilations/youtube_metadata_vol${vol}.txt`;

  const metaContent = fs.readFileSync(metaFile, "utf8");
  const titleMatch = metaContent.match(/TITLE:\s*\n(.*?)\n\nDESCRIPTION:/s);
  const descMatch = metaContent.match(/DESCRIPTION:\s*\n(.*)/s);

  const title = titleMatch ? titleMatch[1].trim() : `Best of Revenge & Entitled People Stories Vol. ${vol}`;
  const description = descMatch ? descMatch[1].trim() : "";

  console.log(`=== Uploading Volume ${vol} ===`);
  console.log(`Title: ${title}`);
  uploadCompilation(videoPath, thumbPath, title, description)
    .then(url => {
      console.log(`=== Volume ${vol} uploaded successfully! URL: ${url} ===`);
      process.exit(0);
    })
    .catch(err => {
      console.error(`=== Upload Volume ${vol} Failed:`, err);
      process.exit(1);
    });
}

module.exports = { uploadCompilation };
