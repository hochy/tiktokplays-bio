const puppeteer = require("puppeteer-core");
const fs = require("fs");
const path = require("path");

async function scheduleYTShort(shortMeta, isImmediatePublish = false) {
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

    // Close any lingering modal
    await ytPage.evaluate(() => {
      const closeBtn = document.querySelector("ytcp-uploads-still-processing-dialog #close-button") ||
                       Array.from(document.querySelectorAll("button, ytcp-button")).find(b => b.innerText?.trim() === "Close");
      if (closeBtn) closeBtn.click();
    });
    await new Promise(r => setTimeout(r, 1500));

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

    console.log("Waiting for file input...");
    await ytPage.waitForSelector("ytcp-uploads-file-picker input[type='file'], input[type='file']", { timeout: 15000 });
    await ytPage.evaluate(() => {
      const inp = document.querySelector("ytcp-uploads-file-picker input[type='file']") || document.querySelector("input[type='file']");
      if (inp) {
        inp.style.display = "block";
        inp.removeAttribute("aria-hidden");
      }
    });

    const fileInput = await ytPage.$("ytcp-uploads-file-picker input[type='file'], input[type='file']");
    const videoFile = shortMeta.file_path;
    console.log(`Uploading Short: ${videoFile}`);
    await fileInput.uploadFile(videoFile);

    console.log("Video uploaded, waiting for title input...");
    await ytPage.waitForSelector("#title-textarea #textbox", { timeout: 30000 });
    await new Promise(r => setTimeout(r, 2000));

    console.log("Setting Title...");
    await ytPage.evaluate((t) => {
      const el = document.querySelector("#title-textarea #textbox");
      el.innerText = t;
      el.dispatchEvent(new InputEvent("input", { bubbles: true }));
      el.dispatchEvent(new Event("change", { bubbles: true }));
    }, shortMeta.title);
    await new Promise(r => setTimeout(r, 1000));

    console.log("Setting Description...");
    await ytPage.evaluate((d) => {
      const el = document.querySelector("#description-textarea #textbox");
      el.innerText = d;
      el.dispatchEvent(new InputEvent("input", { bubbles: true }));
      el.dispatchEvent(new Event("change", { bubbles: true }));
    }, shortMeta.description);
    await new Promise(r => setTimeout(r, 1000));

    console.log("Setting 'Not made for kids'...");
    await ytPage.evaluate(() => {
      const radio = document.querySelector("tp-yt-paper-radio-button[name='VIDEO_MADE_FOR_KIDS_NOT_MFK']") ||
                    document.querySelector("#not-made-for-kids");
      if (radio) radio.click();
    });
    await new Promise(r => setTimeout(r, 1000));

    // Next to Elements
    console.log("Clicking Next to Elements...");
    await ytPage.evaluate(() => {
      const btn = document.querySelector("#next-button");
      if (btn) btn.click();
    });
    await new Promise(r => setTimeout(r, 2500));

    // On Elements: Add Related Video if available
    const relatedTargetVol = shortMeta.index <= 10 ? "Vol. 3" : "Vol. 4";
    console.log(`Looking for Related Video button (targeting ${relatedTargetVol})...`);
    const hasRelatedBtn = await ytPage.evaluate(() => {
      const btns = Array.from(document.querySelectorAll("ytcp-video-element-editor, ytcp-button, button"));
      const addBtn = btns.find(b => b.innerText?.includes("Add") && b.closest("#related-video-row, .related-video-container"));
      if (addBtn) {
        addBtn.click();
        return true;
      }
      return false;
    });

    if (hasRelatedBtn) {
      console.log("Clicked Add Related Video, waiting for video picker...");
      await new Promise(r => setTimeout(r, 2000));
      await ytPage.evaluate((volText) => {
        const rows = Array.from(document.querySelectorAll("ytcp-video-list-cell-video, #video-title, ytcp-video-row"));
        const target = rows.find(r => r.innerText?.includes(volText));
        if (target) target.click();
      }, relatedTargetVol);
      await new Promise(r => setTimeout(r, 1500));
    }

    // Next to Checks
    console.log("Clicking Next to Checks...");
    await ytPage.evaluate(() => {
      const btn = document.querySelector("#next-button");
      if (btn) btn.click();
    });
    await new Promise(r => setTimeout(r, 2000));

    // Next to Visibility
    console.log("Clicking Next to Visibility...");
    await ytPage.evaluate(() => {
      const btn = document.querySelector("#next-button");
      if (btn) btn.click();
    });
    await new Promise(r => setTimeout(r, 2000));

    if (isImmediatePublish) {
      console.log("Setting Public immediate publish...");
      await ytPage.evaluate(() => {
        const pubRadio = document.querySelector("tp-yt-paper-radio-button[name='PUBLIC']") ||
                         document.querySelector("#public-radio-button");
        if (pubRadio) pubRadio.click();
      });
    } else {
      console.log(`Setting Schedule: ${shortMeta.scheduled_date} at ${shortMeta.scheduled_time}...`);
      // Open schedule container
      await ytPage.evaluate(() => {
        const schedHeader = document.querySelector("#schedule-header, #second-container-expand-button");
        if (schedHeader) schedHeader.click();
      });
      await new Promise(r => setTimeout(r, 1000));

      // Fill date and time
      await ytPage.evaluate((sDate, sTime) => {
        const dateInput = document.querySelector("#datepicker-trigger input") || document.querySelector("ytcp-date-picker input");
        if (dateInput) {
          dateInput.value = sDate;
          dateInput.dispatchEvent(new InputEvent("input", { bubbles: true }));
          dateInput.dispatchEvent(new Event("change", { bubbles: true }));
        }
        const timeInput = document.querySelector("#time-of-day-trigger input") || document.querySelector("ytcp-time-of-day-picker input");
        if (timeInput) {
          timeInput.value = sTime;
          timeInput.dispatchEvent(new InputEvent("input", { bubbles: true }));
          timeInput.dispatchEvent(new Event("change", { bubbles: true }));
        }
      }, shortMeta.scheduled_date, shortMeta.scheduled_time);
    }
    await new Promise(r => setTimeout(r, 1000));

    // Click Done / Schedule / Publish
    console.log("Clicking Done / Schedule button...");
    await ytPage.evaluate(() => {
      const btn = document.querySelector("#done-button");
      if (btn) btn.click();
    });
    await new Promise(r => setTimeout(r, 4000));

    // Handle Publish anyway if prompt appears
    await ytPage.evaluate(() => {
      const btns = Array.from(document.querySelectorAll("button, ytcp-button"));
      const btn = btns.find(b => b.innerText?.includes("Publish anyway"));
      if (btn) btn.click();
    });
    await new Promise(r => setTimeout(r, 3000));

    // Close any dialog
    await ytPage.evaluate(() => {
      const closeBtn = document.querySelector("ytcp-uploads-still-processing-dialog #close-button") ||
                       document.querySelector("ytcp-video-share-dialog #close-button") ||
                       Array.from(document.querySelectorAll("button, ytcp-button")).find(b => b.innerText?.trim() === "Close");
      if (closeBtn) closeBtn.click();
    });
    await new Promise(r => setTimeout(r, 2000));

    console.log(`=== Short ${shortMeta.id} scheduled successfully! ===`);
  } finally {
    await browser.disconnect();
  }
}

if (require.main === module) {
  const metadata = JSON.parse(fs.readFileSync("/home/jeremy/PhoneShare/youtube_shorts_batch/shorts_batch2_metadata.json", "utf8"));
  const shortId = process.argv[2] || "short_21";
  const item = metadata.find(m => m.id === shortId);
  if (!item) {
    console.error("Short not found in metadata:", shortId);
    process.exit(1);
  }
  
  // Set date/time based on slot
  item.scheduled_date = "Oct 4, 2026";
  item.scheduled_time = "12:30 PM";

  scheduleYTShort(item, true) // publish first one immediately to catch up morning slot
    .then(() => process.exit(0))
    .catch(err => {
      console.error("Failed:", err);
      process.exit(1);
    });
}

module.exports = { scheduleYTShort };
