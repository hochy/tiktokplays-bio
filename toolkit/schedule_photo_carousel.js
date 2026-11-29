#!/usr/bin/env node
/**
 * schedule_photo_carousel.js
 * Automates uploading and scheduling/posting photo carousels to @fourlights_main on TikTok Studio.
 * 
 * Usage:
 *   node toolkit/schedule_photo_carousel.js --story-id texts_02_bridesmaid_740_invoice --post-now
 *   node toolkit/schedule_photo_carousel.js --story-id texts_02_bridesmaid_740_invoice --date "2026-11-11" --time "17:00"
 */

const puppeteer = require("puppeteer-core");
const fs = require("fs");
const path = require("path");

if (process.stdout._handle?.setBlocking) {
  process.stdout._handle.setBlocking(true);
}
if (process.stderr._handle?.setBlocking) {
  process.stderr._handle.setBlocking(true);
}

const EXPECTED_ACCOUNT = "fourlights_main";
const STORIES_DIR = path.join(__dirname, "../stories/texts_after_dark");
const BASE_CAROUSEL_DIR = "/home/jeremy/PhoneShare/texts_after_dark";

// Parse CLI arguments
const args = process.argv.slice(2);
function getArg(flag) {
  const idx = args.indexOf(flag);
  return idx !== -1 && args[idx + 1] ? args[idx + 1] : null;
}
const storyId = getArg("--story-id");
const batchFileArg = getArg("--batch-file");
const postNow = args.includes("--post-now");
const scheduleDate = getArg("--date"); // e.g. "2026-11-11"
const scheduleTime = getArg("--time"); // e.g. "17:00"

if (!storyId) {
  console.error("❌ Error: --story-id is required.");
  process.exit(1);
}

// Load stories from specified batch file or scan all json in STORIES_DIR
let stories = [];
if (batchFileArg && fs.existsSync(batchFileArg)) {
  stories = JSON.parse(fs.readFileSync(batchFileArg, "utf8"));
} else if (fs.existsSync(STORIES_DIR)) {
  const jsonFiles = fs.readdirSync(STORIES_DIR).filter(f => f.endsWith(".json"));
  for (const jf of jsonFiles) {
    try {
      const content = JSON.parse(fs.readFileSync(path.join(STORIES_DIR, jf), "utf8"));
      if (Array.isArray(content)) stories.push(...content);
    } catch (e) {}
  }
}
const story = stories.find(s => s.id === storyId);
if (!story) {
  console.error(`❌ Error: Story '${storyId}' not found in stories directory`);
  process.exit(1);
}

// Verify slide files exist
const carouselDir = path.join(BASE_CAROUSEL_DIR, storyId, "photo_carousel");
if (!fs.existsSync(carouselDir)) {
  console.error(`❌ Error: Carousel directory not found at ${carouselDir}`);
  process.exit(1);
}
const slideFiles = fs.readdirSync(carouselDir)
  .filter(f => f.startsWith("slide_") && f.endsWith(".png"))
  .sort()
  .map(f => path.join(carouselDir, f));

if (slideFiles.length === 0) {
  console.error(`❌ Error: No slides found in ${carouselDir}`);
  process.exit(1);
}

console.log(`=======================================================`);
console.log(`📸 SCHEDULING PHOTO CAROUSEL: ${story.title}`);
console.log(`🆔 Story ID: ${storyId}`);
console.log(`🖼️ Slides: ${slideFiles.length} files found`);
console.log(`Mode: ${postNow ? "POST NOW (Live)" : `SCHEDULE for ${scheduleDate || "Next Available"} ${scheduleTime || "17:00"}`}`);
console.log(`=======================================================`);

async function verifyAccount(page) {
  if (!page.url().includes("tiktok.com")) return null;
  try {
    const timeoutPromise = new Promise(resolve => setTimeout(() => resolve(null), 3000));
    const evalPromise = page.evaluate(async () => {
      try {
        const res = await fetch("/passport/web/account/info/");
        const data = await res.json();
        return data?.data?.username;
      } catch (e) {
        return null;
      }
    });
    return await Promise.race([evalPromise, timeoutPromise]);
  } catch (err) {
    return null;
  }
}

async function run() {
  const browser = await puppeteer.connect({
    browserURL: "http://127.0.0.1:9222",
    defaultViewport: null
  });

  // Find fourlights_main page strictly from TikTok Studio targets
  const targets = browser.targets().filter(t => t.type() === "page" && t.url().includes("tiktokstudio"));
  let fourlightsPage = null;
  for (const t of targets) {
    const page = await t.page();
    if (page) {
      const user = await verifyAccount(page);
      if (user === EXPECTED_ACCOUNT) {
        fourlightsPage = page;
        break;
      }
    }
  }

  if (!fourlightsPage) {
    console.error(`❌ Security Abort: Could not find an active page for user '${EXPECTED_ACCOUNT}'`);
    await browser.disconnect();
    process.exit(1);
  }

  console.log(`✅ Verified active session for '${EXPECTED_ACCOUNT}'`);

  // Handle pre-navigation discard if already on post page
  try {
    await fourlightsPage.evaluate(() => {
      const btns = Array.from(document.querySelectorAll("button"));
      const d = btns.find(b => ["Discard", "Discard edits", "Leave"].includes(b.innerText?.trim()));
      if (d) d.click();
    });
    await new Promise(r => setTimeout(r, 1000));
    await fourlightsPage.evaluate(() => {
      const btns = Array.from(document.querySelectorAll("button"));
      const d = btns.find(b => ["Discard", "Discard edits", "Leave"].includes(b.innerText?.trim()));
      if (d) d.click();
    });
    await new Promise(r => setTimeout(r, 1000));
  } catch (e) {}

  // Navigate to photo upload route
  console.log("Navigating to Photo Upload tab...");
  const targetUploadUrl = "https://www.tiktok.com/tiktokstudio/upload?from=upload&tab=photo";
  if (!fourlightsPage.url().includes("tab=photo")) {
    await fourlightsPage.goto(targetUploadUrl, {
      waitUntil: "domcontentloaded",
      timeout: 30000
    });
  } else {
    await fourlightsPage.reload({
      waitUntil: "domcontentloaded",
      timeout: 30000
    });
  }
  await new Promise(r => setTimeout(r, 4000));

  // Discard any draft popup if present
  await fourlightsPage.evaluate(() => {
    const btns = Array.from(document.querySelectorAll("button"));
    const d = btns.find(b => b.innerText?.trim() === "Discard");
    if (d) d.click();
  });
  await new Promise(r => setTimeout(r, 1000));

  // Wait for file input
  console.log("Waiting for file input...");
  await fourlightsPage.waitForSelector("input[type=\"file\"]", { timeout: 20000 });
  const fileInput = await fourlightsPage.$("input[type=\"file\"]");

  console.log(`Uploading ${slideFiles.length} slides...`);
  await fileInput.uploadFile(...slideFiles);

  console.log("Waiting for photo editor to load...");
  await fourlightsPage.waitForFunction(() => {
    return window.location.href.includes("/upload/post/photo") ||
           document.querySelector(".public-DraftEditor-content") !== null ||
           document.querySelector("input[placeholder*=\"Title\"]") !== null;
  }, { timeout: 40000 });
  await new Promise(r => setTimeout(r, 4000));

  console.log(`Current URL: ${fourlightsPage.url()}`);

  // Fill Title
  console.log("Filling title...");
  const titleInput = await fourlightsPage.$("input[class*=\"titleInput\"], input[placeholder*=\"title\" i], input[placeholder*=\"Title\"]");
  if (titleInput) {
    await titleInput.click({ clickCount: 3 });
    await titleInput.type(story.title.slice(0, 85), { delay: 50 });
    console.log(`  Set title: "${story.title.slice(0, 85)}"`);
  } else {
    console.warn("  Title input not found, skipping title field.");
  }

  // Fill Description / Caption in Draft.js
  console.log("Filling caption & hashtags...");
  await fourlightsPage.waitForSelector(".public-DraftEditor-content", { timeout: 20000 });
  await fourlightsPage.evaluate(() => {
    const el = document.querySelector(".public-DraftEditor-content");
    if (el) el.scrollIntoView({ block: "center" });
  });
  await fourlightsPage.click(".public-DraftEditor-content");
  await new Promise(r => setTimeout(r, 400));
  await fourlightsPage.keyboard.down("Control");
  await fourlightsPage.keyboard.press("KeyA");
  await fourlightsPage.keyboard.up("Control");
  await fourlightsPage.keyboard.press("Backspace");
  await fourlightsPage.keyboard.press("Delete");
  await new Promise(r => setTimeout(r, 500));

  const captionText = story.tiktok_caption || `${story.title} 💀 Drop a follow for daily drama 💀 #textstory #texts #storytime #relatable`;
  console.log(`  Typing caption (${captionText.length} chars)...`);
  await fourlightsPage.keyboard.type(captionText, { delay: 15 });
  await new Promise(r => setTimeout(r, 1000));

  // Dismiss any hashtag autocomplete popover
  await fourlightsPage.keyboard.press("Escape");
  await new Promise(r => setTimeout(r, 500));
  console.log("  Caption entered and popovers dismissed.");

  // Add Sound
  console.log("Selecting background sound...");
  const addSoundClicked = await fourlightsPage.evaluate(() => {
    const btns = Array.from(document.querySelectorAll("button"));
    const addSound = btns.find(b => b.innerText?.trim() === "Add sound");
    if (addSound) {
      addSound.scrollIntoView({ block: "center" });
      addSound.click();
      return true;
    }
    return false;
  });

  if (addSoundClicked) {
    console.log("  Sound modal opened. Searching for music...");
    await new Promise(r => setTimeout(r, 2000));
    const searchInput = await fourlightsPage.$("input[placeholder*=\"Search\"]");
    if (searchInput) {
      await searchInput.type("Venus and Flower", { delay: 50 });
      await fourlightsPage.keyboard.press("Enter");
      await new Promise(r => setTimeout(r, 2500));

      // Select first result or Use button
      const soundSelected = await fourlightsPage.evaluate(() => {
        const useBtns = Array.from(document.querySelectorAll("button")).filter(b => b.innerText?.trim() === "Use");
        if (useBtns.length > 0) {
          useBtns[0].click();
          return true;
        }
        return false;
      });
      console.log(`  Sound selected: ${soundSelected ? "Yes (Venus and Flower)" : "Retained default sound"}`);
    }
  }
  await new Promise(r => setTimeout(r, 2000));

  // Handle Post Now vs Schedule
  if (postNow) {
    console.log("Posting carousel immediately...");
    const postClicked = await fourlightsPage.evaluate(() => {
      const btns = Array.from(document.querySelectorAll("button"));
      const p = btns.find(b => b.innerText?.trim() === "Post" && b.className.includes("Button__root--type-primary"));
      if (p) {
        p.scrollIntoView({ block: "center" });
        p.click();
        return true;
      }
      return false;
    });

    if (!postClicked) {
      throw new Error("Could not find primary 'Post' button!");
    }

    console.log("Post clicked! Waiting for publish confirmation...");
    await new Promise(r => setTimeout(r, 8000));
    await fourlightsPage.screenshot({ path: path.join(__dirname, `../photo_carousel_${storyId}_published.png`) });
    console.log(`🎉 SUCCESS: Carousel '${story.title}' posted live to @fourlights_main!`);
  } else {
    // Schedule mode
    console.log(`Scheduling carousel for ${scheduleDate || "Next Available"} at ${scheduleTime || "17:00"}...`);
    // Select schedule radio
    await fourlightsPage.evaluate(() => {
      const radio = document.querySelector("input[value=\"schedule\"]");
      if (radio) {
        radio.scrollIntoView({ block: "center" });
        radio.click();
      }
    });
    await new Promise(r => setTimeout(r, 1500));

    // Parse target date and time
    let targetDay = null;
    if (scheduleDate) {
      const parts = scheduleDate.split("-");
      targetDay = parseInt(parts[2] || parts[0], 10);
    }
    const [targetHour, targetMin] = (scheduleTime || "17:00").split(":");

    // 1. Set Date
    if (targetDay) {
      console.log(`Setting TikTok schedule date: Day ${targetDay}...`);
      const newDateTrigger = await fourlightsPage.evaluate(() => {
        const el = document.querySelector("[aria-label=\"Select date\"]");
        if (!el) return null;
        el.scrollIntoView({ block: "center" });
        const r = el.getBoundingClientRect();
        return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
      });

      if (newDateTrigger) {
        console.log("  Using modern DatePicker UI...");
        await fourlightsPage.mouse.click(newDateTrigger.x, newDateTrigger.y);
        await new Promise(r => setTimeout(r, 800));

        const needsNextMonth = await fourlightsPage.evaluate((tDay) => {
          const days = Array.from(document.querySelectorAll(".DatePicker__day"));
          // If target day number already exists in current calendar view, don't advance month
          const existsInView = days.some(d => d.innerText.trim() === String(tDay));
          return !existsInView;
        }, targetDay);

        if (needsNextMonth) {
          console.log(`  Day ${targetDay} not in current calendar view. Advancing month...`);
          const nextBtnBox = await fourlightsPage.evaluate(() => {
            const btn = document.querySelector("button[aria-label=\"Next month\"]");
            if (!btn) return null;
            const r = btn.getBoundingClientRect();
            return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
          });
          if (nextBtnBox) {
            await fourlightsPage.mouse.click(nextBtnBox.x, nextBtnBox.y);
            await new Promise(r => setTimeout(r, 600));
          }
        }

        const dayBox = await fourlightsPage.evaluate((tDay) => {
          const days = Array.from(document.querySelectorAll(".DatePicker__day"));
          const d = days.find(el => el.innerText.trim() === String(tDay) && !el.disabled);
          if (!d) return null;
          const r = d.getBoundingClientRect();
          return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
        }, targetDay);

        if (!dayBox) {
          throw new Error(`Target day ${targetDay} not found or disabled in DatePicker`);
        }
        await fourlightsPage.mouse.click(dayBox.x, dayBox.y);
        await new Promise(r => setTimeout(r, 600));
        console.log(`  Selected day ${targetDay} via modern DatePicker.`);
      } else {
        console.log("  Using legacy DatePicker UI...");
        const dateInputBox = await fourlightsPage.evaluate(() => {
          const inputs = document.querySelectorAll(".scheduled-picker .TUXTextInputCore-input");
          if (!inputs[1]) return null;
          inputs[1].scrollIntoView({ block: "center", inline: "center" });
          const r = inputs[1].getBoundingClientRect();
          return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
        });
        if (!dateInputBox) {
          throw new Error("Date input not found in scheduled-picker");
        }
        await fourlightsPage.mouse.click(dateInputBox.x, dateInputBox.y);
        await new Promise(r => setTimeout(r, 800));

        const dayBox = await fourlightsPage.evaluate((tDay) => {
          const days = Array.from(document.querySelectorAll(".calendar-wrapper .day.valid"));
          const d = days.find(el => el.innerText.trim() === String(tDay));
          if (!d) return null;
          const r = d.getBoundingClientRect();
          return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
        }, targetDay);

        if (!dayBox) {
          throw new Error(`Target day ${targetDay} not found or disabled in DatePicker`);
        }
        await fourlightsPage.mouse.click(dayBox.x, dayBox.y);
        await new Promise(r => setTimeout(r, 600));
        console.log(`  Selected day ${targetDay} via legacy DatePicker.`);
      }
    }

    // 2. Set Time
    console.log(`Setting TikTok schedule time: ${targetHour}:${targetMin}...`);
    const newTimeTrigger = await fourlightsPage.evaluate(() => {
      const el = document.querySelector("[aria-label=\"Select time\"]");
      if (!el) return null;
      el.scrollIntoView({ block: "center" });
      const r = el.getBoundingClientRect();
      return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
    });

    if (newTimeTrigger) {
      console.log("  Using modern TimePicker UI...");
      await fourlightsPage.mouse.click(newTimeTrigger.x, newTimeTrigger.y);
      await new Promise(r => setTimeout(r, 800));

      const hBox = await fourlightsPage.evaluate((h) => {
        const hCol = document.querySelector(".TimePicker__column[aria-label=\"Hours\"]");
        if (!hCol) return null;
        const btn = Array.from(hCol.querySelectorAll("button")).find(b => b.innerText.trim() === h);
        if (!btn) return null;
        btn.scrollIntoView({ block: "center" });
        const r = btn.getBoundingClientRect();
        return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
      }, targetHour);
      if (!hBox) throw new Error(`Hour ${targetHour} not found in TimePicker`);
      await fourlightsPage.mouse.click(hBox.x, hBox.y);
      await new Promise(r => setTimeout(r, 400));

      const mBox = await fourlightsPage.evaluate((m) => {
        const mCol = document.querySelector(".TimePicker__column[aria-label=\"Minutes\"]");
        if (!mCol) return null;
        const btn = Array.from(mCol.querySelectorAll("button")).find(b => b.innerText.trim() === m);
        if (!btn) return null;
        btn.scrollIntoView({ block: "center" });
        const r = btn.getBoundingClientRect();
        return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
      }, targetMin);
      if (!mBox) throw new Error(`Minute ${targetMin} not found in TimePicker`);
      await fourlightsPage.mouse.click(mBox.x, mBox.y);
      await new Promise(r => setTimeout(r, 400));

      await fourlightsPage.keyboard.press("Escape");
      await new Promise(r => setTimeout(r, 500));
    } else {
      console.log("  Using legacy TimePicker UI...");
      const timeInputBox = await fourlightsPage.evaluate(() => {
        const inputs = document.querySelectorAll(".scheduled-picker .TUXTextInputCore-input");
        if (!inputs[0]) return null;
        inputs[0].scrollIntoView({ block: "center", inline: "center" });
        const r = inputs[0].getBoundingClientRect();
        return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
      });
      if (timeInputBox) {
        await fourlightsPage.mouse.click(timeInputBox.x, timeInputBox.y);
        await new Promise(r => setTimeout(r, 800));

        const hBox = await fourlightsPage.evaluate((h) => {
          const spans = Array.from(document.querySelectorAll(".tiktok-timepicker-option-text.tiktok-timepicker-left"));
          const match = spans.find(s => s.innerText.trim() === h);
          if (!match) return null;
          match.scrollIntoView({ block: "center" });
          const r = match.getBoundingClientRect();
          return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
        }, targetHour);
        if (hBox) await fourlightsPage.mouse.click(hBox.x, hBox.y);
        await new Promise(r => setTimeout(r, 400));

        const mBox = await fourlightsPage.evaluate((m) => {
          const spans = Array.from(document.querySelectorAll(".tiktok-timepicker-option-text.tiktok-timepicker-right"));
          const match = spans.find(s => s.innerText.trim() === m);
          if (!match) return null;
          match.scrollIntoView({ block: "center" });
          const r = match.getBoundingClientRect();
          return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
        }, targetMin);
        if (mBox) await fourlightsPage.mouse.click(mBox.x, mBox.y);
        await new Promise(r => setTimeout(r, 400));

        await fourlightsPage.keyboard.press("Escape");
        await new Promise(r => setTimeout(r, 500));
      }
    }

    // 3. Click Schedule button
    console.log("Clicking Schedule button...");
    const scheduleBtnClicked = await fourlightsPage.evaluate(() => {
      const btns = Array.from(document.querySelectorAll("button"));
      const s = btns.find(b => b.innerText?.trim() === "Schedule" && b.className.includes("Button__root--type-primary"));
      if (s) {
        s.scrollIntoView({ block: "center" });
        s.click();
        return true;
      }
      return false;
    });

    if (!scheduleBtnClicked) {
      throw new Error("Could not find primary 'Schedule' button!");
    }

    console.log("Schedule clicked! Waiting for confirmation...");
    await new Promise(r => setTimeout(r, 6000));
    await fourlightsPage.evaluate(() => {
      const btns = Array.from(document.querySelectorAll("button"));
      const m = btns.find(b => b.innerText?.trim() === "Manage your posts");
      if (m) m.click();
    });
    await new Promise(r => setTimeout(r, 4000));
    await fourlightsPage.screenshot({ path: path.join(__dirname, `../photo_carousel_${storyId}_scheduled.png`) });
    console.log(`🎉 SUCCESS: Carousel '${story.title}' scheduled on @fourlights_main!`);
  }

  await browser.disconnect();
}

run().catch(err => {
  console.error("❌ Execution error:", err.message);
  process.exit(1);
});
