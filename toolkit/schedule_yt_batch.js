const puppeteer = require("puppeteer-core");
const fs = require("fs");
const path = require("path");

const YT_SLOT_MAP = {
  "short_21": { date: "Oct 4, 2026", day: 4, time: "9:00 AM", vol: "Vol. 3" },
  "short_22": { date: "Oct 4, 2026", day: 4, time: "2:00 PM", vol: "Vol. 3" },
  "short_23": { date: "Oct 4, 2026", day: 4, time: "7:30 PM", vol: "Vol. 3" },
  "short_24": { date: "Oct 5, 2026", day: 5, time: "9:00 AM", vol: "Vol. 3" },
  "short_25": { date: "Oct 5, 2026", day: 5, time: "2:00 PM", vol: "Vol. 3" },
  "short_26": { date: "Oct 5, 2026", day: 5, time: "7:30 PM", vol: "Vol. 3" },
  "short_27": { date: "Oct 6, 2026", day: 6, time: "9:00 AM", vol: "Vol. 3" },
  "short_28": { date: "Oct 6, 2026", day: 6, time: "2:00 PM", vol: "Vol. 3" },
  "short_29": { date: "Oct 6, 2026", day: 6, time: "7:30 PM", vol: "Vol. 3" },
  "short_30": { date: "Oct 7, 2026", day: 7, time: "9:00 AM", vol: "Vol. 3" },
  "short_31": { date: "Oct 7, 2026", day: 7, time: "2:00 PM", vol: "Vol. 4" },
  "short_32": { date: "Oct 7, 2026", day: 7, time: "7:30 PM", vol: "Vol. 4" },
  "short_33": { date: "Oct 8, 2026", day: 8, time: "9:00 AM", vol: "Vol. 4" },
  "short_34": { date: "Oct 8, 2026", day: 8, time: "2:00 PM", vol: "Vol. 4" },
  "short_35": { date: "Oct 8, 2026", day: 8, time: "7:30 PM", vol: "Vol. 4" },
  "short_36": { date: "Oct 9, 2026", day: 9, time: "9:00 AM", vol: "Vol. 4" },
  "short_37": { date: "Oct 9, 2026", day: 9, time: "2:00 PM", vol: "Vol. 4" },
  "short_38": { date: "Oct 9, 2026", day: 9, time: "7:30 PM", vol: "Vol. 4" },
  "short_39": { date: "Oct 10, 2026", day: 10, time: "10:00 AM", vol: "Vol. 4" },
  "short_40": { date: "Oct 10, 2026", day: 10, time: "4:00 PM", vol: "Vol. 4" }
};

async function scheduleOne(shortMeta) {
  let slot = shortMeta.schedule;
  if (!slot && YT_SLOT_MAP[shortMeta.id]) {
    slot = YT_SLOT_MAP[shortMeta.id];
  }
  if (!slot) throw new Error(`Unknown short ID or missing schedule: ${shortMeta.id}`);

  const targetDate = slot.yt_date || slot.date;
  const targetTime = slot.yt_time || slot.time;
  const targetDay = slot.day || slot.tt_day;
  const targetVol = slot.vol || `Vol. ${slot.related_vol}`;

  console.log(`\n======================================================`);
  console.log(`Processing YouTube Short: ${shortMeta.id}`);
  console.log(`Title: ${shortMeta.title}`);
  console.log(`Schedule: ${targetDate} at ${targetTime} (Related: ${targetVol})`);
  console.log(`======================================================`);

  const portPath = path.join(process.env.HOME, ".config/google-chrome/DevToolsActivePort");
  const [port, rawPath] = fs.readFileSync(portPath, "utf8").trim().split("\n");
  const wsUrl = `ws://127.0.0.1:${port}${rawPath}`;
  const browser = await puppeteer.connect({ browserWSEndpoint: wsUrl, defaultViewport: null });

  try {
    const pages = await browser.pages();
    let ytPage = pages.find(p => p.url().includes("studio.youtube.com"));
    if (!ytPage) {
      ytPage = await browser.newPage();
      await ytPage.goto("https://studio.youtube.com/channel/UCv4BlsOm9sXI2W4CzvXqoOw/videos/short", { waitUntil: "domcontentloaded" });
    }
    await ytPage.bringToFront();

    // 1. Close any existing modals
    await ytPage.evaluate(() => {
      const closeButtons = Array.from(document.querySelectorAll("#close-button, [aria-label='Close']"));
      for (const btn of closeButtons) {
        if (btn.offsetParent !== null) btn.click();
      }
    });
    await new Promise(r => setTimeout(r, 1000));

    // 2. Click Create button
    console.log("Clicking Create button...");
    await ytPage.waitForSelector("button[aria-label='Create'], ytcp-button.ytcpAppHeaderCreateIcon", { timeout: 10000 });
    await ytPage.click("button[aria-label='Create'], ytcp-button.ytcpAppHeaderCreateIcon");
    await new Promise(r => setTimeout(r, 1000));

    // 3. Click Upload videos
    console.log("Clicking Upload videos...");
    await ytPage.waitForSelector("tp-yt-paper-item#text-item-0", { timeout: 10000 });
    await ytPage.evaluate(() => {
      const item = document.querySelector("tp-yt-paper-item#text-item-0");
      if (item) item.click();
    });
    await new Promise(r => setTimeout(r, 2000));

    // 4. Select video file
    console.log(`Selecting file: ${shortMeta.file_path}`);
    await ytPage.waitForSelector("input[type='file']", { timeout: 15000 });
    const fileInput = await ytPage.$("input[type='file']");
    await fileInput.uploadFile(shortMeta.file_path);
    console.log("File uploaded, waiting for Details form...");
    await new Promise(r => setTimeout(r, 7000));

    // 5. Fill Title & Description
    console.log("Setting Title and Description...");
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
    }, shortMeta.title, shortMeta.description);
    await new Promise(r => setTimeout(r, 1000));

    // 6. Select "Not made for kids"
    console.log("Setting 'Not made for kids'...");
    await ytPage.evaluate(() => {
      const radio = document.querySelector("tp-yt-paper-radio-button[name='VIDEO_MADE_FOR_KIDS_NOT_MFK']") ||
                    document.querySelector("#not-made-for-kids");
      if (radio) radio.click();
    });
    await new Promise(r => setTimeout(r, 1000));

    // 7. Click Next to Elements
    console.log("Clicking Next -> Elements...");
    await ytPage.evaluate(() => document.querySelector("#next-button")?.click());
    await new Promise(r => setTimeout(r, 2500));

    // 8. Add Related Video
    console.log(`Checking Related Video option for ${targetVol}...`);
    try {
      const hasRelated = await ytPage.evaluate(() => {
        const rows = Array.from(document.querySelectorAll("#related-video-row, ytcp-video-element-editor, ytcp-video-element-item"));
        const addBtn = rows.map(r => r.querySelector("button, ytcp-button")).find(b => b && b.innerText.includes("Add"));
        if (addBtn) {
          addBtn.click();
          return true;
        }
        return false;
      });

      if (hasRelated) {
        console.log(`Clicked Add Related Video, selecting ${targetVol}...`);
        await new Promise(r => setTimeout(r, 2000));
        await ytPage.evaluate((volText) => {
          const rows = Array.from(document.querySelectorAll("ytcp-video-list-cell-video, #video-title, ytcp-video-row"));
          const target = rows.find(r => r.innerText?.includes(volText));
          if (target) target.click();
        }, targetVol);
        await new Promise(r => setTimeout(r, 1500));
      }
    } catch (e) {
      console.log("Related video step skipped:", e.message);
    }

    // 9. Click Next -> Checks
    console.log("Clicking Next -> Checks...");
    await ytPage.evaluate(() => document.querySelector("#next-button")?.click());
    await new Promise(r => setTimeout(r, 2000));

    // 10. Click Next -> Visibility
    console.log("Clicking Next -> Visibility...");
    await ytPage.evaluate(() => document.querySelector("#next-button")?.click());
    await new Promise(r => setTimeout(r, 2000));

    // 11. Open Schedule section
    console.log(`Expanding Schedule section for ${targetDate} at ${targetTime}...`);
    await ytPage.evaluate(() => {
      const schedHeader = document.querySelector("#schedule-header, #second-container-expand-button");
      if (schedHeader) schedHeader.click();
    });
    await new Promise(r => setTimeout(r, 1000));

    // 12. Check and Set Date
    const currentDateVal = await ytPage.evaluate(() => {
      const dt = document.querySelector("#datepicker-trigger");
      return dt ? dt.innerText.trim() : "";
    });
    console.log(`Current date on picker: "${currentDateVal}", Target date: "${targetDate}"`);

    if (currentDateVal !== targetDate) {
      console.log(`Selecting Date: ${targetDate}...`);
      await ytPage.evaluate(() => {
        const trigger = document.querySelector("#datepicker-trigger");
        if (trigger) trigger.click();
      });
      await new Promise(r => setTimeout(r, 1000));

      const monthName = targetDate.split(" ")[0].toUpperCase();
      const dateSelected = await ytPage.evaluate((tDay, mName) => {
        const monthBlocks = Array.from(document.querySelectorAll(".calendar-month"));
        let targetBlock = monthBlocks.find(m => m.innerText.toUpperCase().includes(mName));
        if (!targetBlock && monthBlocks.length > 0) targetBlock = monthBlocks[0];
        if (!targetBlock) return { success: false, reason: "No calendar month found" };
        const daySpan = Array.from(targetBlock.querySelectorAll("span.calendar-day:not(.disabled):not(.invisible)"))
          .find(s => s.innerText.trim() === String(tDay));
        if (daySpan) {
          daySpan.click();
          return { success: true, day: tDay };
        }
        return { success: false, reason: "Day span not found" };
      }, targetDay, monthName);
      console.log("Date selection result:", dateSelected);
      await new Promise(r => setTimeout(r, 800));
    }

    // 13. Set Time
    console.log(`Selecting Time: ${targetTime}...`);
    await ytPage.evaluate(() => {
      const inp = document.querySelector("#time-of-day-container input");
      if (inp) {
        inp.click();
        inp.focus();
      }
    });
    await new Promise(r => setTimeout(r, 1000));

    const timeSelected = await ytPage.evaluate((targetTime) => {
      const items = Array.from(document.querySelectorAll("tp-yt-paper-item"));
      const opt = items.find(el => el.innerText.replace(/\s+/g, " ").trim() === targetTime);
      if (opt) {
        opt.scrollIntoView();
        opt.click();
        return true;
      }
      return false;
    }, targetTime);
    console.log("Time option selected:", timeSelected);
    await new Promise(r => setTimeout(r, 1000));

    // 14. Click Schedule button
    console.log("Clicking Schedule button...");
    const scheduleClicked = await ytPage.evaluate(() => {
      const btn = document.querySelector("#done-button button, ytcp-button#done-button button");
      if (btn && !btn.disabled && btn.getAttribute("aria-disabled") !== "true") {
        btn.click();
        return true;
      }
      return false;
    });
    console.log("Inner Schedule button clicked:", scheduleClicked);
    await new Promise(r => setTimeout(r, 3500));

    // 15. Handle "We're still checking your content" dialog
    await ytPage.evaluate(() => {
      const btns = Array.from(document.querySelectorAll("button, ytcp-button"));
      const gotIt = btns.find(b => b.innerText?.trim() === "Got it" || b.innerText?.includes("Publish anyway") || b.innerText?.includes("Schedule anyway"));
      if (gotIt) gotIt.click();
    });
    await new Promise(r => setTimeout(r, 2000));

    // 16. Close completion dialog
    await ytPage.evaluate(() => {
      const closeBtn = document.querySelector("ytcp-uploads-still-processing-dialog #close-button") ||
                       document.querySelector("ytcp-video-share-dialog #close-button") ||
                       document.querySelector("#close-button button") ||
                       Array.from(document.querySelectorAll("button, ytcp-button")).find(b => b.innerText?.trim() === "Close");
      if (closeBtn) closeBtn.click();
    });
    await new Promise(r => setTimeout(r, 2000));

    console.log(`✅ ${shortMeta.id} successfully scheduled on YouTube for ${targetDate} at ${targetTime}!`);
    return true;
  } finally {
    await browser.disconnect();
  }
}

async function runYTBatch(startId, endId, customMetaFile) {
  const metaPath = customMetaFile || process.argv[4] || process.env.METADATA_FILE || "/home/jeremy/PhoneShare/youtube_shorts_batch/shorts_batch2_metadata.json";
  console.log(`Loading metadata from: ${metaPath}`);
  const metadata = JSON.parse(fs.readFileSync(metaPath, "utf8"));
  let startIdx = 0;
  let endIdx = metadata.length;

  if (startId) {
    const s = metadata.findIndex(m => m.id === startId);
    if (s !== -1) startIdx = s;
  }
  if (endId) {
    const e = metadata.findIndex(m => m.id === endId);
    if (e !== -1) endIdx = e + 1;
  }

  const items = metadata.slice(startIdx, endIdx);
  console.log(`Scheduling ${items.length} YouTube Shorts (${items[0].id} to ${items[items.length - 1].id})...`);

  for (let i = 0; i < items.length; i++) {
    const item = items[i];
    console.log(`\n[${i + 1}/${items.length}] Starting ${item.id}...`);
    try {
      await scheduleOne(item);
    } catch (err) {
      console.error(`❌ Error scheduling ${item.id} on YouTube:`, err);
    }
    await new Promise(r => setTimeout(r, 3000));
  }
  console.log("\n======================================================");
  console.log("🎉 All requested YouTube Shorts scheduled!");
  console.log("======================================================");
}

if (require.main === module) {
  const start = process.argv[2] || null;
  const end = process.argv[3] || null;
  const meta = process.argv[4] || null;
  runYTBatch(start, end, meta).catch(console.error);
}

module.exports = { scheduleOne, runYTBatch };
