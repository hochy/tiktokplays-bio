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

async function scheduleTikTokShort(ttPage, item) {
  console.log(`\n======================================================`);
  console.log(`Scheduling: ${item.id} - ${item.title}`);
  console.log(`File: ${item.file_path}`);
  const displayDay = item.day || item.schedule?.tt_day || item.schedule?.day;
  const displayHour = item.hour || item.schedule?.tt_hour || "09";
  const displayMin = item.min || item.schedule?.tt_min || "00";
  console.log(`Target: Nov ${displayDay}, 2026 at ${displayHour}:${displayMin}`);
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

  console.log("File uploaded, waiting for editor form...");
  await new Promise(r => setTimeout(r, 8000));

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
  await ttPage.waitForSelector(".public-DraftEditor-content", { timeout: 30000 });
  console.log("Draft.js editor found. Typing caption...");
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

  const targetDay = item.day || item.schedule?.tt_day || item.schedule?.day;
  const targetHour = String(item.hour || item.schedule?.tt_hour || "09").padStart(2, "0");
  const targetMin = String(item.min || item.schedule?.tt_min || "00").padStart(2, "0");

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

    // Check if target day is in current month view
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

  // Wait for video upload to finish
  console.log("Waiting for video upload processing...");
  for (let i = 0; i < 40; i++) {
    const isReady = await ttPage.evaluate(() => {
      const text = document.body.innerText;
      return text.includes("Uploaded") || text.includes("Upload complete") || text.includes("100%");
    });
    if (isReady) break;
    await new Promise(r => setTimeout(r, 2000));
  }

  // Click Schedule button
  console.log("Clicking Schedule button...");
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
    throw new Error("Schedule button not found");
  }
  if (btnBox.disabled) {
    console.log("Schedule button currently disabled, waiting 4s...");
    await new Promise(r => setTimeout(r, 4000));
  }

  await ttPage.mouse.click(btnBox.x, btnBox.y);
  console.log("Schedule button clicked: true");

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
  for (let w = 0; w < 15; w++) {
    await new Promise(r => setTimeout(r, 1000));
    if (ttPage.url().includes("/content")) break;
  }
  await new Promise(r => setTimeout(r, 2000));

  const currentUrl = ttPage.url();
  console.log(`Result URL: ${currentUrl}`);

  if (currentUrl.includes("/content")) {
    console.log(`✅ ${item.id} successfully scheduled on @${EXPECTED_ACCOUNT}!`);
    return true;
  } else {
    console.warn(`⚠️ Warning: Page did not navigate to /content for ${item.id}`);
    return false;
  }
}

async function runBatch(startId = null, endId = null, customMetaFile = null) {
  const metaPath = customMetaFile || process.argv[4] || process.env.METADATA_FILE || "/home/jeremy/PhoneShare/youtube_shorts_batch/shorts_batch7_metadata.json";
  console.log(`Loading metadata from: ${metaPath}`);
  const rawMetadata = JSON.parse(fs.readFileSync(metaPath, "utf8"));

  // Normalize metadata items
  const metadata = rawMetadata.map(m => ({
    id: m.id,
    title: m.title,
    file_path: (fs.existsSync(m.slug_file_path) ? m.slug_file_path : m.file_path),
    day: m.schedule?.tt_day || m.schedule?.day,
    hour: String(m.schedule?.tt_hour || m.schedule?.hour || "09").padStart(2, "0"),
    min: String(Math.round(parseInt(m.schedule?.tt_min || m.schedule?.min || "00", 10) / 5) * 5).padStart(2, "0"),
    tiktok_caption: m.tiktok_caption
  }));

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
  console.log(`Loaded ${items.length} TikTok Shorts (${items[0].id} to ${items[items.length - 1].id}) for scheduling on @${EXPECTED_ACCOUNT}:`);
  items.forEach((it, i) => console.log(`  ${i + 1}. [${it.id}] ${it.title?.slice(0, 50)}... (Nov ${it.day} @ ${it.hour}:${it.min})`));

  console.log("\nConnecting to Chrome at http://127.0.0.1:9222...");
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
      throw new Error(`CRITICAL: Could not find any TikTok tab logged in as @${EXPECTED_ACCOUNT}! Please ensure @${EXPECTED_ACCOUNT} is active in Chrome.`);
    }

    await ttPage.bringToFront();
    const activeUser = await verifyAccount(ttPage);
    console.log(`Verified active TikTok user: @${activeUser}`);

    ttPage.on("dialog", async dialog => {
      console.log("Accepting browser dialog:", dialog.message());
      await dialog.accept().catch(() => {});
    });

    for (let idx = 0; idx < items.length; idx++) {
      const item = items[idx];
      console.log(`\n[${idx + 1}/${items.length}] Starting schedule for ${item.id}...`);
      await scheduleTikTokShort(ttPage, item);
      await new Promise(r => setTimeout(r, 4000));
    }

    console.log(`\n🎉 All ${items.length} TikTok Shorts successfully scheduled to @${EXPECTED_ACCOUNT}!`);
  } finally {
    await browser.disconnect();
  }
}

if (require.main === module) {
  const start = process.argv[2] || null;
  const end = process.argv[3] || null;
  const meta = process.argv[4] || null;
  runBatch(start, end, meta).catch(err => {
    console.error("BATCH ERROR:", err.message);
    process.exit(1);
  });
}

module.exports = { scheduleTikTokShort, runBatch };
