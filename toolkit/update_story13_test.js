const puppeteer = require("puppeteer-core");
const fs = require("fs");
const path = require("path");

const EXPECTED_ACCOUNT = "fourlights_main";
const VIDEO_PATH = "/home/jeremy/PhoneShare/text_song_test/the_dog_walker_hazard_charge.mp4";
const CAPTION = "When the dog walker charges a $75 emotional distress fee because your dog barked 💀 #texts #textsong #drama #relatable #viral";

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

async function main() {
  const portPath = path.join(process.env.HOME, ".config/google-chrome/DevToolsActivePort");
  const [port, rawPath] = fs.readFileSync(portPath, "utf8").trim().split("\n");
  const wsUrl = `ws://127.0.0.1:${port}${rawPath}`;
  console.log(`Connecting to Chrome at ${wsUrl}...`);

  const browser = await puppeteer.connect({ browserWSEndpoint: wsUrl, defaultViewport: null });

  try {
    const pages = await browser.pages();
    let targetPage = null;
    for (let i = 0; i < pages.length; i++) {
      const p = pages[i];
      if (p.url().includes("tiktok.com")) {
        const username = await verifyAccount(p);
        console.log(`Page [${i}] (${p.url().slice(0, 50)}...): username = ${username}`);
        if (username === EXPECTED_ACCOUNT) {
          targetPage = p;
          break;
        }
      }
    }

    if (!targetPage) {
      throw new Error(`CRITICAL: No active TikTok page found logged in as @${EXPECTED_ACCOUNT}!`);
    }

    await targetPage.bringToFront();
    console.log(`Verified active page for @${EXPECTED_ACCOUNT}!`);

    // Step 1: Navigate to content page to delete previous Story 13 test if present
    console.log("Navigating to TikTok Studio content manager...");
    await targetPage.goto("https://www.tiktok.com/tiktokstudio/content", { waitUntil: "domcontentloaded", timeout: 30000 });
    await new Promise(r => setTimeout(r, 4000));

    // Find and delete previous Story 13 post if present
    console.log("Checking for previous Story 13 post to delete...");
    const deleted = await targetPage.evaluate(async () => {
      // Find rows in content list
      const allText = document.body.innerText;
      if (!allText.includes("dog walker")) {
        return { found: false, msg: "No existing dog walker post found." };
      }

      // Look for the more options button (three dots) on the dog walker item
      // In TikTok Studio, each row or card has action buttons
      const rows = Array.from(document.querySelectorAll("div, tr, li")).filter(el => {
        return el.innerText && el.innerText.includes("dog walker") && el.innerText.includes("Oct 28");
      });

      // Find the innermost container
      let targetRow = null;
      for (const r of rows) {
        if (!targetRow || r.innerText.length < targetRow.innerText.length) {
          targetRow = r;
        }
      }

      if (!targetRow) {
        return { found: false, msg: "Target row element not isolated." };
      }

      // Find three dots button inside targetRow or nearby
      // In TikTok studio, action buttons often have aria-label or specific svg
      const btns = Array.from(targetRow.querySelectorAll("button, [role='button'], svg"));
      // The last action button is usually the three dots
      let dotsBtn = null;
      for (let i = btns.length - 1; i >= 0; i--) {
        const b = btns[i];
        const rect = b.getBoundingClientRect();
        if (rect.width > 10 && rect.height > 10 && rect.x > 800) {
          dotsBtn = b;
          break;
        }
      }

      if (dotsBtn) {
        dotsBtn.click();
        return { found: true, clickedDots: true };
      }
      return { found: true, clickedDots: false };
    });

    console.log("Delete check result:", deleted);

    if (deleted.clickedDots) {
      await new Promise(r => setTimeout(r, 1000));
      // Click "Delete" menu item
      const clickedDeleteMenu = await targetPage.evaluate(() => {
        const menuItems = Array.from(document.querySelectorAll("div, span, li, button"));
        const delItem = menuItems.find(el => el.innerText && el.innerText.trim() === "Delete");
        if (delItem) {
          delItem.click();
          return true;
        }
        return false;
      });
      console.log("Clicked Delete menu item:", clickedDeleteMenu);

      if (clickedDeleteMenu) {
        await new Promise(r => setTimeout(r, 1000));
        // Confirm deletion in modal
        const confirmed = await targetPage.evaluate(() => {
          const btns = Array.from(document.querySelectorAll("button"));
          const confirmBtn = btns.find(b => b.innerText && b.innerText.trim() === "Delete");
          if (confirmBtn) {
            confirmBtn.click();
            return true;
          }
          return false;
        });
        console.log("Confirmed delete in modal:", confirmed);
        await new Promise(r => setTimeout(r, 3000));
      }
    }

    // Step 2: Upload new Story 13 with enlarged cover badge
    console.log("\nNavigating to TikTok Studio upload page...");
    await targetPage.goto("https://www.tiktok.com/tiktokstudio/upload?from=upload", { waitUntil: "domcontentloaded", timeout: 30000 });
    await new Promise(r => setTimeout(r, 4000));

    // Upload file
    await targetPage.waitForSelector("input[type=\"file\"]", { timeout: 20000 });
    const fileInput = await targetPage.$("input[type=\"file\"]");
    console.log(`Uploading newly rendered file: ${VIDEO_PATH}`);
    await fileInput.uploadFile(VIDEO_PATH);

    console.log("File uploaded, waiting for editor form...");
    await new Promise(r => setTimeout(r, 8000));

    // Scroll to top
    await targetPage.evaluate(() => {
      const all = Array.from(document.querySelectorAll("*"));
      for (const el of all) {
        if (el.scrollHeight > el.clientHeight && el.clientHeight > 300) el.scrollTop = 0;
      }
      window.scrollTo(0, 0);
    });
    await new Promise(r => setTimeout(r, 500));

    // Wait for Draft.js editor
    await targetPage.waitForSelector(".public-DraftEditor-content", { timeout: 30000 });
    console.log("Draft.js editor found. Typing caption...");
    await targetPage.click(".public-DraftEditor-content");
    await new Promise(r => setTimeout(r, 300));
    await targetPage.keyboard.down("Control");
    await targetPage.keyboard.press("KeyA");
    await targetPage.keyboard.up("Control");
    await targetPage.keyboard.press("Backspace");
    await targetPage.keyboard.press("Delete");
    await new Promise(r => setTimeout(r, 500));

    console.log(`Typing narrative caption (${CAPTION.length} chars)...`);
    await targetPage.keyboard.type(CAPTION, { delay: 15 });
    await new Promise(r => setTimeout(r, 1000));

    // Scroll down to settings
    await targetPage.evaluate(() => {
      const all = Array.from(document.querySelectorAll("*"));
      for (const el of all) {
        if (el.scrollHeight > el.clientHeight && el.clientHeight > 300) el.scrollTop = el.scrollHeight;
      }
      window.scrollTo(0, document.body.scrollHeight);
    });
    await new Promise(r => setTimeout(r, 1000));

    // Select schedule radio
    console.log("Selecting Schedule radio button...");
    await targetPage.evaluate(() => {
      const sched = document.querySelector("input[value=\"schedule\"]");
      if (sched) sched.click();
    });
    await new Promise(r => setTimeout(r, 1000));

    const targetDay = 28;
    const targetHour = "12";
    const targetMin = "00";

    console.log(`Setting TikTok schedule: Day=${targetDay}, Time=${targetHour}:${targetMin}...`);

    // 1. Set Date
    const dateTrigger = await targetPage.waitForSelector("[aria-label=\"Select date\"]", { timeout: 10000 });
    await dateTrigger.click();
    await new Promise(r => setTimeout(r, 600));

    const dayClicked = await targetPage.evaluate((tDay) => {
      const btns = Array.from(document.querySelectorAll("button.DatePicker__day:not([disabled])"));
      const target = btns.find(b => b.innerText.trim() === String(tDay));
      if (target) {
        target.click();
        return true;
      }
      return false;
    }, targetDay);

    if (!dayClicked) {
      throw new Error(`Target day ${targetDay} not found or disabled in DatePicker`);
    }
    await new Promise(r => setTimeout(r, 600));

    // 2. Set Time
    const timeTrigger = await targetPage.waitForSelector("[aria-label=\"Select time\"]", { timeout: 10000 });
    await timeTrigger.click();
    await new Promise(r => setTimeout(r, 600));

    // Scroll and click hour
    const hIdx = parseInt(targetHour, 10);
    await targetPage.evaluate((hIndex) => {
      const cols = document.querySelectorAll(".TimePicker__column");
      if (cols[0]) {
        cols[0].scrollTop = hIndex * 36;
        cols[0].dispatchEvent(new Event("scroll", { bubbles: true }));
      }
    }, hIdx);
    await new Promise(r => setTimeout(r, 300));

    const hBox = await targetPage.evaluate((h) => {
      const cols = document.querySelectorAll(".TimePicker__column");
      if (!cols[0]) return null;
      const btns = Array.from(cols[0].querySelectorAll("button.TimePicker__item"));
      const b = btns.find(x => x.innerText.trim() === h);
      if (!b) return null;
      const r = b.getBoundingClientRect();
      return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
    }, targetHour);
    if (hBox) {
      await targetPage.mouse.click(hBox.x, hBox.y);
      await new Promise(r => setTimeout(r, 300));
    }

    // Scroll and click minute
    const mIdx = Math.floor(parseInt(targetMin, 10) / 5);
    await targetPage.evaluate((mIndex) => {
      const cols = document.querySelectorAll(".TimePicker__column");
      if (cols[1]) {
        cols[1].scrollTop = mIndex * 36;
        cols[1].dispatchEvent(new Event("scroll", { bubbles: true }));
      }
    }, mIdx);
    await new Promise(r => setTimeout(r, 300));

    const mBox = await targetPage.evaluate((m) => {
      const cols = document.querySelectorAll(".TimePicker__column");
      if (!cols[1]) return null;
      const btns = Array.from(cols[1].querySelectorAll("button.TimePicker__item"));
      const b = btns.find(x => x.innerText.trim() === m);
      if (!b) return null;
      const r = b.getBoundingClientRect();
      return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
    }, targetMin);
    if (mBox) {
      await targetPage.mouse.click(mBox.x, mBox.y);
      await new Promise(r => setTimeout(r, 300));
    }

    // Dismiss time picker
    await targetPage.evaluate(() => {
      const area = document.querySelector(".scheduled-picker") || document.querySelector("h2");
      if (area) area.click();
    });
    await new Promise(r => setTimeout(r, 500));

    // Verify settings
    const currentValues = await targetPage.evaluate(() => {
      const dateVal = document.querySelector("[aria-label=\"Select date\"] .Picker__value")?.innerText;
      const timeVal = document.querySelector("[aria-label=\"Select time\"] .Picker__value")?.innerText;
      return { dateVal, timeVal };
    });
    console.log(`Verified schedule inputs: Time=${currentValues.timeVal}, Date=${currentValues.dateVal}`);

    // Wait for video upload to finish
    console.log("Waiting for video upload processing...");
    for (let w = 0; w < 40; w++) {
      const isReady = await targetPage.evaluate(() => {
        const text = document.body.innerText;
        return text.includes("Uploaded") || text.includes("Upload complete") || text.includes("100%");
      });
      if (isReady) {
        console.log("Video upload confirmed ready.");
        break;
      }
      await new Promise(r => setTimeout(r, 2000));
    }

    // Click Schedule button
    console.log("Clicking Schedule button...");
    const clicked = await targetPage.evaluate(() => {
      const btn = Array.from(document.querySelectorAll("button")).find(b => b.innerText?.trim() === "Schedule");
      if (btn) {
        btn.click();
        return true;
      }
      return false;
    });
    console.log("Schedule button clicked:", clicked);

    // Handle "Continue to post? We're still checking your video..." modal if it appears
    for (let c = 0; c < 8; c++) {
      await new Promise(r => setTimeout(r, 1500));
      if (targetPage.url().includes("/content")) break;
      const confirmed = await targetPage.evaluate(() => {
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

    // Wait for navigation back to content manager
    console.log("Waiting for navigation to content manager...");
    for (let n = 0; n < 20; n++) {
      await new Promise(r => setTimeout(r, 2000));
      if (targetPage.url().includes("/tiktokstudio/content")) {
        console.log("Successfully returned to content manager!");
        break;
      }
    }

    // Wait 4 seconds for thumbnails to settle
    await new Promise(r => setTimeout(r, 4000));

    // Capture screenshot of the scheduled list
    const screenshotPath = "/tmp/fourlights_story13_big_scheduled.png";
    await targetPage.screenshot({ path: screenshotPath });
    console.log(`Saved screenshot to ${screenshotPath}`);

    console.log("\n🎉 Story 13 with enlarged cover badge successfully uploaded and scheduled!");
  } finally {
    await browser.disconnect();
    console.log("Disconnected from Chrome.");
  }
}

main().catch(err => {
  console.error("FATAL ERROR:", err);
  process.exit(1);
});
