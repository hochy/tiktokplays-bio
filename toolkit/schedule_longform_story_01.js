#!/usr/bin/env node
/**
 * Autonomous TikTok Studio Scheduler for Long-Form Pilot Story 01:
 * "The IT Admin Who Logged Everything"
 * Channel: @tiktokplaygames
 */

const puppeteer = require("puppeteer-core");
const fs = require("fs");
const path = require("path");

const EXPECTED_ACCOUNT = "tiktokplaygames";

async function verifyAccount(page) {
  try {
    const info = await page.evaluate(async () => {
      try {
        const res = await fetch("/passport/web/account/info/");
        const data = await res.json();
        return data?.data?.username;
      } catch (e) {
        return null;
      }
    });
    return info;
  } catch (err) {
    return null;
  }
}

async function scheduleVideo(ttPage, item) {
  console.log(`\n======================================================`);
  console.log(`🎬 Scheduling: ${item.id} - ${item.title}`);
  console.log(`📁 File: ${item.file_path}`);
  console.log(`⏰ Target: Nov ${item.day}, 2026 at ${item.hour}:${item.min} CST`);
  console.log(`======================================================`);

  if (!fs.existsSync(item.file_path)) {
    throw new Error(`File not found: ${item.file_path}`);
  }

  // Security check: Verify account is STILL tiktokplaygames
  const activeUser = await verifyAccount(ttPage);
  if (activeUser !== EXPECTED_ACCOUNT) {
    throw new Error(`SECURITY ABORT: Active user is "${activeUser}"! Expected "${EXPECTED_ACCOUNT}".`);
  }

  await ttPage.bringToFront();

  // Navigate or reload upload page
  if (!ttPage.url().includes("/tiktokstudio/upload")) {
    console.log("Navigating to TikTok Studio upload page...");
    await ttPage.goto("https://www.tiktok.com/tiktokstudio/upload?from=upload", { waitUntil: "domcontentloaded", timeout: 30000 });
    await new Promise(r => setTimeout(r, 4000));
  } else {
    console.log("Resetting upload page via reload...");
    await ttPage.reload({ waitUntil: "domcontentloaded", timeout: 30000 });
    await new Promise(r => setTimeout(r, 4000));
  }

  // Handle "Discard" button if unsaved previous edit draft warning is present
  await ttPage.evaluate(() => {
    const btns = Array.from(document.querySelectorAll("button"));
    const d = btns.find(b => b.innerText?.trim() === "Discard");
    if (d) {
      console.log("Discarding unsaved previous edit draft...");
      d.click();
    }
  });
  await new Promise(r => setTimeout(r, 1000));

  // Wait for file input
  await ttPage.waitForSelector("input[type=\"file\"]", { timeout: 20000 });
  const fileInput = await ttPage.$("input[type=\"file\"]");
  console.log(`Uploading file: ${item.file_path}`);
  await fileInput.uploadFile(item.file_path);

  console.log("File selected. Waiting for editor form to mount...");
  await new Promise(r => setTimeout(r, 6000));

  // Scroll to top
  await ttPage.evaluate(() => {
    const all = Array.from(document.querySelectorAll("*"));
    for (const el of all) {
      if (el.scrollHeight > el.clientHeight && el.clientHeight > 300) el.scrollTop = 0;
    }
    window.scrollTo(0, 0);
  });
  await new Promise(r => setTimeout(r, 500));

  // Wait for Draft.js editor
  await ttPage.waitForSelector(".public-DraftEditor-content", { timeout: 45000 });
  console.log("Draft.js editor found. Setting caption...");
  await ttPage.click(".public-DraftEditor-content");
  await new Promise(r => setTimeout(r, 300));
  await ttPage.keyboard.down("Control");
  await ttPage.keyboard.press("KeyA");
  await ttPage.keyboard.up("Control");
  await ttPage.keyboard.press("Backspace");
  await ttPage.keyboard.press("Delete");
  await new Promise(r => setTimeout(r, 500));

  const finalCaption = item.tiktok_caption || item.title || "";
  console.log(`Typing narrative caption (${finalCaption.length} chars)...`);
  await ttPage.keyboard.type(finalCaption, { delay: 15 });
  await new Promise(r => setTimeout(r, 1000));

  // Select schedule radio
  console.log("Selecting Schedule radio button...");
  await ttPage.evaluate(() => {
    const sched = document.querySelector("input[value=\"schedule\"]");
    if (sched) {
      sched.scrollIntoView({ block: "center" });
      sched.click();
    }
  });
  await new Promise(r => setTimeout(r, 1000));

  // Dismiss any autocomplete popovers from typing hashtags
  await ttPage.keyboard.press("Escape");
  await new Promise(r => setTimeout(r, 400));
  await ttPage.evaluate(() => {
    const headings = Array.from(document.querySelectorAll("h1, h2, h3, h4, div"));
    const s = headings.find(el => el.innerText === "Settings");
    if (s) s.click();
  });
  await new Promise(r => setTimeout(r, 400));

  const targetDay = item.day;
  const targetHour = String(item.hour).padStart(2, "0");
  const targetMin = String(item.min).padStart(2, "0");

  console.log(`Setting TikTok schedule: Day=${targetDay}, Time=${targetHour}:${targetMin}...`);

  // 1. Set Date
  const newDateTrigger = await ttPage.evaluate(() => {
    const el = document.querySelector("[aria-label=\"Select date\"]");
    if (!el) return null;
    el.scrollIntoView({ block: "center" });
    const r = el.getBoundingClientRect();
    return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
  });

  if (newDateTrigger) {
    console.log("Using modern DatePicker UI...");
    await ttPage.mouse.click(newDateTrigger.x, newDateTrigger.y);
    await new Promise(r => setTimeout(r, 800));

    const needsNextMonth = await ttPage.evaluate((tDay) => {
      const days = Array.from(document.querySelectorAll(".DatePicker__day"));
      const existsInView = days.some(d => d.innerText.trim() === String(tDay));
      return !existsInView;
    }, targetDay);

    if (needsNextMonth) {
      console.log(`Day ${targetDay} not in current calendar view. Advancing month...`);
      const nextBtnBox = await ttPage.evaluate(() => {
        const btn = document.querySelector("button[aria-label=\"Next month\"]");
        if (!btn) return null;
        const r = btn.getBoundingClientRect();
        return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
      });
      if (nextBtnBox) {
        await ttPage.mouse.click(nextBtnBox.x, nextBtnBox.y);
        await new Promise(r => setTimeout(r, 600));
      }
    }

    const dayBox = await ttPage.evaluate((tDay) => {
      const days = Array.from(document.querySelectorAll(".DatePicker__day"));
      const d = days.find(el => el.innerText.trim() === String(tDay) && !el.disabled);
      if (!d) return null;
      const r = d.getBoundingClientRect();
      return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
    }, targetDay);

    if (!dayBox) {
      throw new Error(`Target day ${targetDay} not found or disabled in DatePicker`);
    }
    await ttPage.mouse.click(dayBox.x, dayBox.y);
    await new Promise(r => setTimeout(r, 600));
  } else {
    // Legacy DatePicker
    console.log("Using legacy DatePicker UI...");
    const dateInputBox = await ttPage.evaluate(() => {
      const inputs = document.querySelectorAll(".scheduled-picker .TUXTextInputCore-input");
      if (!inputs[1]) return null;
      inputs[1].scrollIntoView({ block: "center", inline: "center" });
      const r = inputs[1].getBoundingClientRect();
      return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
    });
    if (!dateInputBox) {
      throw new Error("Date input not found in scheduled-picker");
    }
    await ttPage.mouse.click(dateInputBox.x, dateInputBox.y);
    await new Promise(r => setTimeout(r, 800));

    const needsNextMonth = await ttPage.evaluate((tDay) => {
      const cal = document.querySelector(".calendar-wrapper");
      if (!cal) return false;
      const days = Array.from(cal.querySelectorAll(".day"));
      const existsInView = days.some(el => el.innerText.trim() === String(tDay));
      return !existsInView;
    }, targetDay);

    if (needsNextMonth) {
      console.log(`Day ${targetDay} not in current calendar view. Advancing month...`);
      const arrowBox = await ttPage.evaluate(() => {
        const arrows = document.querySelectorAll(".calendar-wrapper .arrow");
        if (!arrows[1]) return null;
        const r = arrows[1].getBoundingClientRect();
        return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
      });
      if (arrowBox) {
        await ttPage.mouse.click(arrowBox.x, arrowBox.y);
        await new Promise(r => setTimeout(r, 600));
      }
    }

    const dayBox = await ttPage.evaluate((tDay) => {
      const days = Array.from(document.querySelectorAll(".calendar-wrapper .day.valid"));
      const d = days.find(el => el.innerText.trim() === String(tDay));
      if (!d) return null;
      const r = d.getBoundingClientRect();
      return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
    }, targetDay);

    if (!dayBox) {
      throw new Error(`Target day ${targetDay} not found or disabled in DatePicker`);
    }
    await ttPage.mouse.click(dayBox.x, dayBox.y);
    await new Promise(r => setTimeout(r, 600));
  }

  // 2. Set Time
  console.log(`Setting TikTok schedule time: ${targetHour}:${targetMin}...`);
  const newTimeTrigger = await ttPage.evaluate(() => {
    const el = document.querySelector("[aria-label=\"Select time\"]");
    if (!el) return null;
    el.scrollIntoView({ block: "center" });
    const r = el.getBoundingClientRect();
    return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
  });

  if (newTimeTrigger) {
    console.log("Using modern TimePicker UI...");
    await ttPage.mouse.click(newTimeTrigger.x, newTimeTrigger.y);
    await new Promise(r => setTimeout(r, 800));

    // Click Hour
    const hBox = await ttPage.evaluate((h) => {
      const hCol = document.querySelector(".TimePicker__column[aria-label=\"Hours\"]");
      if (!hCol) return null;
      const btn = Array.from(hCol.querySelectorAll("button")).find(b => b.innerText.trim() === h);
      if (!btn) return null;
      btn.scrollIntoView({ block: "center" });
      const r = btn.getBoundingClientRect();
      return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
    }, targetHour);
    if (!hBox) throw new Error(`Hour ${targetHour} not found in TimePicker`);
    await ttPage.mouse.click(hBox.x, hBox.y);
    await new Promise(r => setTimeout(r, 400));

    // Click Minute
    const mBox = await ttPage.evaluate((m) => {
      const mCol = document.querySelector(".TimePicker__column[aria-label=\"Minutes\"]");
      if (!mCol) return null;
      const btn = Array.from(mCol.querySelectorAll("button")).find(b => b.innerText.trim() === m);
      if (!btn) return null;
      btn.scrollIntoView({ block: "center" });
      const r = btn.getBoundingClientRect();
      return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
    }, targetMin);
    if (!mBox) throw new Error(`Minute ${targetMin} not found in TimePicker`);
    await ttPage.mouse.click(mBox.x, mBox.y);
    await new Promise(r => setTimeout(r, 400));

    // Dismiss time picker
    await ttPage.keyboard.press("Escape");
    await new Promise(r => setTimeout(r, 300));
    await ttPage.evaluate(() => {
      const headings = Array.from(document.querySelectorAll("h1, h2, h3, h4, div"));
      const s = headings.find(el => el.innerText === "Settings");
      if (s) s.click();
    });
    await new Promise(r => setTimeout(r, 600));
  } else {
    // Legacy TimePicker
    console.log("Using legacy TimePicker UI...");
    const timeInputBox = await ttPage.evaluate(() => {
      const inputs = document.querySelectorAll(".scheduled-picker .TUXTextInputCore-input");
      if (!inputs[0]) return null;
      inputs[0].scrollIntoView({ block: "center", inline: "center" });
      const r = inputs[0].getBoundingClientRect();
      return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
    });
    if (!timeInputBox) {
      throw new Error("Time input not found in scheduled-picker");
    }
    await ttPage.mouse.click(timeInputBox.x, timeInputBox.y);
    await new Promise(r => setTimeout(r, 600));

    // Click Hour
    await ttPage.evaluate((h) => {
      const hours = Array.from(document.querySelectorAll(".tiktok-timepicker-left"));
      const item = hours.find(el => el.innerText.trim() === h);
      if (item) {
        item.scrollIntoView({ block: "center" });
        item.click();
      }
    }, targetHour);
    await new Promise(r => setTimeout(r, 400));

    // Click Minute
    await ttPage.evaluate((m) => {
      const mins = Array.from(document.querySelectorAll(".tiktok-timepicker-right"));
      const item = mins.find(el => el.innerText.trim() === m);
      if (item) {
        item.scrollIntoView({ block: "center" });
        item.click();
      }
    }, targetMin);
    await new Promise(r => setTimeout(r, 400));

    // Dismiss time picker
    await ttPage.evaluate(() => {
      const title = document.querySelector(".scheduled-title-container") || document.querySelector("h2");
      if (title) title.click();
    });
    await new Promise(r => setTimeout(r, 600));
  }

  // Verify settings
  const currentValues = await ttPage.evaluate(() => {
    const dNew = document.querySelector("[aria-label=\"Select date\"] .Picker__value")?.innerText;
    const tNew = document.querySelector("[aria-label=\"Select time\"] .Picker__value")?.innerText;
    if (dNew || tNew) {
      return { dateVal: dNew, timeVal: tNew };
    }
    const inputs = Array.from(document.querySelectorAll(".scheduled-picker .TUXTextInputCore-input"));
    return {
      timeVal: inputs[0]?.value,
      dateVal: inputs[1]?.value
    };
  });
  console.log(`Verified schedule inputs: Time=${currentValues.timeVal}, Date=${currentValues.dateVal}`);

  // Robust upload wait loop (up to 300 seconds for large files)
  console.log("Waiting for video upload processing & transcoding...");
  let uploadReady = false;
  for (let i = 0; i < 150; i++) {
    uploadReady = await ttPage.evaluate(() => {
      const text = document.body.innerText;
      const hasUploadedText = text.includes("Uploaded") || text.includes("Upload complete") || text.includes("100%");
      const btn = Array.from(document.querySelectorAll("button")).find(b => b.innerText?.trim() === "Schedule");
      const btnEnabled = btn && !btn.disabled;
      return hasUploadedText && btnEnabled;
    });
    if (uploadReady) {
      console.log(`Upload processing complete & Schedule button ready after ~${(i + 1) * 2}s.`);
      break;
    }
    await new Promise(r => setTimeout(r, 2000));
  }

  // Final check on Schedule button
  const btnBox = await ttPage.evaluate(() => {
    const btn = Array.from(document.querySelectorAll("button")).find(b => b.innerText?.trim() === "Schedule");
    if (btn) {
      btn.scrollIntoView({ block: "center" });
      const r = btn.getBoundingClientRect();
      return { x: r.x + r.width / 2, y: r.y + r.height / 2, disabled: btn.disabled };
    }
    return null;
  });

  if (!btnBox) {
    throw new Error("Schedule button not found on page");
  }
  if (btnBox.disabled) {
    console.log("Warning: Schedule button still disabled. Waiting extra 10s...");
    await new Promise(r => setTimeout(r, 10000));
  }

  console.log("Clicking Schedule button...");
  await ttPage.mouse.click(btnBox.x, btnBox.y);

  // Handle confirmation modal if prompted
  await new Promise(r => setTimeout(r, 2500));
  await ttPage.evaluate(() => {
    const btns = Array.from(document.querySelectorAll("button"));
    const confirm = btns.find(b => {
      const t = b.innerText?.trim()?.toLowerCase();
      return t === "schedule anyway" || t === "post now" || t === "confirm";
    });
    if (confirm) {
      console.log("Found confirmation button:", confirm.innerText);
      confirm.click();
    }
  });

  console.log("Waiting for navigation to content manager...");
  let navigated = false;
  for (let w = 0; w < 30; w++) {
    await new Promise(r => setTimeout(r, 1000));
    if (ttPage.url().includes("/content")) {
      navigated = true;
      break;
    }
  }

  await new Promise(r => setTimeout(r, 3000));
  console.log(`Finished scheduling step. Current URL: ${ttPage.url()}`);
}

async function run() {
  const trailerItem = {
    id: "story_01_trailer",
    title: "The IT Admin Who Logged Everything (Trailer)",
    file_path: "/home/jeremy/PhoneShare/longform/trailer_01_the_it_admin_who_logged_everything.mp4",
    day: 15,
    hour: "14",
    min: "00",
    tiktok_caption: "When the CEO installed keystroke stalkerware on 400 employee laptops... he forgot who controls the network. 💀 Full 13-min story on our profile! #workplace #revenge #it #tech #storytime"
  };

  const fullStoryItem = {
    id: "story_01_full",
    title: "The IT Admin Who Logged Everything (Full 13-Min Story)",
    file_path: "/home/jeremy/PhoneShare/longform/story_01_the_it_admin_who_logged_everything.mp4",
    day: 15,
    hour: "20",
    min: "00",
    tiktok_caption: "The IT Admin Who Logged Everything (Full 13-Minute Story) 🎧 Tap Full Screen to watch in landscape! #longform #storytime #techrevenge #maliciouscompliance"
  };

  console.log("Connecting to Chrome on port 9222...");
  const browser = await puppeteer.connect({ browserURL: "http://127.0.0.1:9222", defaultViewport: null });

  try {
    const pages = await browser.pages();
    let ttPage = null;
    for (const p of pages) {
      if (p.url().includes("tiktok.com")) {
        const u = await verifyAccount(p);
        if (u === EXPECTED_ACCOUNT) {
          ttPage = p;
          break;
        }
      }
    }

    if (!ttPage) {
      throw new Error(`CRITICAL: No TikTok tab found for @${EXPECTED_ACCOUNT}!`);
    }

    console.log(`Found active tab for @${EXPECTED_ACCOUNT}: ${ttPage.url()}`);

    ttPage.on("dialog", async dialog => {
      console.log("Accepting browser dialog:", dialog.message());
      await dialog.accept().catch(() => {});
    });

    // 1. Schedule Trailer Video
    await scheduleVideo(ttPage, trailerItem);
    await new Promise(r => setTimeout(r, 5000));

    // 2. Schedule Full Story Video
    await scheduleVideo(ttPage, fullStoryItem);
    await new Promise(r => setTimeout(r, 5000));

    // 3. Capture verification screenshot
    const screenshotPath = "/home/jeremy/.gemini/antigravity/brain/168244b0-fe53-4ca8-8a8d-7adba60ad03d/tiktokplaygames_story01_scheduled_verified.png";
    await ttPage.screenshot({ path: screenshotPath });
    console.log(`\n🎉 Verification screenshot saved to ${screenshotPath}`);

  } finally {
    await browser.disconnect();
  }
}

run().catch(err => {
  console.error("FATAL ERROR:", err);
  process.exit(1);
});
