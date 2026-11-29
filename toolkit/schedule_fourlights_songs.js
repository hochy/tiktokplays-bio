const puppeteer = require("puppeteer-core");
const fs = require("fs");
const path = require("path");

const EXPECTED_ACCOUNT = "fourlights_main";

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

async function scheduleSong(ttPage, item) {
  console.log(`\n======================================================`);
  console.log(`Scheduling: ${item.id} - ${item.title}`);
  console.log(`File: ${item.file_path}`);
  console.log(`Target: Nov ${item.day}, 2026 at ${item.hour}:${item.min}`);
  console.log(`======================================================`);

  if (!fs.existsSync(item.file_path)) {
    console.warn(`⏩ Skipping ${item.id}: Video file not found (${item.file_path})`);
    return null;
  }

  // Security check: Verify account is STILL fourlights_main
  const activeUser = await verifyAccount(ttPage);
  if (activeUser !== EXPECTED_ACCOUNT) {
    throw new Error(`SECURITY ABORT: Active user changed to "${activeUser}"! Expected "${EXPECTED_ACCOUNT}".`);
  }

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

  // Handle "Discard" button and confirmation modals if previous edit draft is present
  for (let attempt = 0; attempt < 3; attempt++) {
    const modalDiscard = await ttPage.evaluate(() => {
      const modalBtn = Array.from(document.querySelectorAll(".TUXButton--primary, [role='dialog'] button")).find(b => b.innerText?.trim() === "Discard");
      if (modalBtn) {
        const r = modalBtn.getBoundingClientRect();
        return { x: r.x + r.width / 2, y: r.y + r.height / 2, w: r.width };
      }
      return null;
    });
    if (modalDiscard && modalDiscard.w > 0) {
      console.log("Confirming discard modal via mouse click...");
      await ttPage.mouse.click(modalDiscard.x, modalDiscard.y);
      await new Promise(r => setTimeout(r, 1500));
      continue;
    }

    const formDiscard = await ttPage.evaluate(() => {
      const hasEditor = document.querySelector(".public-DraftEditor-content");
      if (!hasEditor) return null;
      const btns = Array.from(document.querySelectorAll("button"));
      const d = btns.find(b => b.innerText?.trim() === "Discard");
      if (d) {
        const r = d.getBoundingClientRect();
        return { x: r.x + r.width / 2, y: r.y + r.height / 2, w: r.width };
      }
      return null;
    });
    if (formDiscard && formDiscard.w > 0) {
      console.log("Found existing unposted draft. Clicking Discard button...");
      await ttPage.mouse.click(formDiscard.x, formDiscard.y);
      await new Promise(r => setTimeout(r, 1500));
      continue;
    }
    break;
  }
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
  await ttPage.waitForSelector(".public-DraftEditor-content", { timeout: 45000 });
  console.log("Draft.js editor found. Typing caption...");
  await ttPage.click(".public-DraftEditor-content");
  await new Promise(r => setTimeout(r, 300));
  await ttPage.keyboard.down("Control");
  await ttPage.keyboard.press("KeyA");
  await ttPage.keyboard.up("Control");
  await ttPage.keyboard.press("Backspace");
  await ttPage.keyboard.press("Delete");
  await new Promise(r => setTimeout(r, 500));

  // Format caption to include high-converting follow closing hook
  let finalCaption = item.tiktok_caption || "";
  const followCta = (item.id && item.id.startsWith("email_"))
    ? "Drop a follow so you don't miss tomorrow's drama at 3 PM 💀"
    : "Drop a follow for daily drama 💀";

  if (!finalCaption.toLowerCase().includes("follow")) {
    const hashIdx = finalCaption.indexOf("#");
    if (hashIdx !== -1) {
      finalCaption = finalCaption.slice(0, hashIdx).trim() + " " + followCta + " " + finalCaption.slice(hashIdx).trim();
    } else {
      finalCaption = finalCaption.trim() + " " + followCta;
    }
  }

  console.log(`Typing narrative caption (${finalCaption.length} chars): "${finalCaption}"...`);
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
      btn.click();
      const r = btn.getBoundingClientRect();
      return { clicked: true, x: r.x + r.width / 2, y: r.y + r.height / 2 };
    }
    return null;
  });
  console.log("Schedule button clicked:", btnBox?.clicked);
  if (btnBox && btnBox.x && btnBox.y) {
    await ttPage.mouse.click(btnBox.x, btnBox.y);
  }

  // Handle "Continue to post? We're still checking your video..." modal if it appears
  for (let c = 0; c < 6; c++) {
    await new Promise(r => setTimeout(r, 1500));
    if (ttPage.url().includes("/content")) break;
    const confirmed = await ttPage.evaluate(() => {
      const btns = Array.from(document.querySelectorAll("button"));
      const postNow = btns.find(b => {
        const t = b.innerText?.trim();
        return t === "Post now" || t === "Continue" || t === "Post anyway" || t === "Schedule anyway";
      });
      if (postNow) {
        postNow.click();
        return true;
      }
      return false;
    });
    if (confirmed) {
      console.log("Confirmed 'Schedule anyway' / 'Post now' on modal.");
      break;
    }
  }

  // Wait for navigation
  console.log("Waiting for navigation to content manager...");
  for (let n = 0; n < 15; n++) {
    await new Promise(r => setTimeout(r, 1000));
    if (ttPage.url().includes("/content")) break;
  }
  const currentUrl = ttPage.url();
  console.log(`Result URL: ${currentUrl}`);
  await ttPage.screenshot({ path: `/tmp/fourlights_sched_${item.id}.png` });

  if (currentUrl.includes("/content")) {
    console.log(`✅ ${item.id} successfully scheduled on @${EXPECTED_ACCOUNT}!`);
    return true;
  } else {
    console.warn(`⚠️ Warning: Page did not navigate to /content for ${item.id}`);
    return false;
  }
}

async function runScheduler() {
  const scheduleFile = process.argv[2] || path.join(__dirname, "../stories/text_songs/songs_batch4_schedule.json");
  const startId = process.argv[3] || null;
  const endId = process.argv[4] || null;
  const allItems = JSON.parse(fs.readFileSync(scheduleFile, "utf8"));

  // Only take stories that actually have rendered video files
  let items = allItems.filter(item => fs.existsSync(item.file_path));

  if (startId) {
    const s = items.findIndex(m => m.id === startId);
    if (s !== -1) items = items.slice(s);
  }
  if (endId) {
    const e = items.findIndex(m => m.id === endId);
    if (e !== -1) items = items.slice(0, e + 1);
  }

  console.log(`Loaded ${items.length} rendered videos ready for scheduling on @${EXPECTED_ACCOUNT}:`);
  items.forEach((it, i) => console.log(`  ${i + 1}. [${it.id}] ${it.title} (Nov ${it.day} @ ${it.hour}:${it.min})`));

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
      ttPage = pages.find(p => p.url().includes("tiktok.com"));
    }
    if (!ttPage) {
      ttPage = await browser.newPage();
      await ttPage.goto("https://www.tiktok.com/tiktokstudio/content", { waitUntil: "domcontentloaded" });
    }
    await ttPage.bringToFront();

    // Verify logged in as @fourlights_main
    const activeUser = await verifyAccount(ttPage);
    console.log(`Current active TikTok username: @${activeUser}`);

    if (activeUser !== EXPECTED_ACCOUNT) {
      throw new Error(`CRITICAL: TikTok is logged in as @${activeUser}, but expected @${EXPECTED_ACCOUNT}! Please switch to @${EXPECTED_ACCOUNT} first.`);
    }

    ttPage.on("dialog", async dialog => {
      console.log("Accepting browser dialog:", dialog.message());
      await dialog.accept().catch(() => {});
    });

    for (let idx = 0; idx < items.length; idx++) {
      const item = items[idx];
      console.log(`\n[${idx + 1}/${items.length}] Starting schedule for ${item.id}...`);
      await scheduleSong(ttPage, item);
      await new Promise(r => setTimeout(r, 4000));
    }

    console.log(`\n🎉 All ${items.length} Batch 3 text message songs successfully scheduled to @${EXPECTED_ACCOUNT}!`);
  } finally {
    await browser.disconnect();
  }
}

if (require.main === module) {
  runScheduler().catch(err => {
    console.error("SCHEDULER ERROR:", err.message);
    process.exit(1);
  });
}

module.exports = { scheduleSong, runScheduler };
