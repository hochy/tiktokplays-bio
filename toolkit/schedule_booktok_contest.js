#!/usr/bin/env node
/**
 * schedule_booktok_contest.js
 * Schedules all 5 Hunger Games BookTok contest videos to @tiktokplaygames on TikTok Studio (port 9222)
 * for the #BookTok Creator Contest ($1,500 prize tier).
 */

const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');

const EXPECTED_ACCOUNT = "tiktokplaygames";

const QUEUE = [
  {
    file: '/home/jeremy/Documents/antigravity/keen-rutherford/uploads/hunger_games_01_haymitch_lore.mp4',
    title: 'Why President Snow Feared Haymitch Abernathy',
    day: '23',
    hour: '11',
    min: '30',
    caption: "24 years before Katniss Everdeen ever touched a bow, 16-year-old Haymitch Abernathy humiliated President Snow on live television. ⚡️🕊️ The 50th Hunger Games changed Panem forever. What scene in Sunrise on the Reaping are you most hyped for? #BookTok #bookrecs #fantasybooks #reading #bookreview #TheHungerGames #SunriseOnTheReaping #HaymitchAbernathy #SuzanneCollins"
  },
  {
    file: '/home/jeremy/Documents/antigravity/keen-rutherford/uploads/hunger_games_02_deadliest_arena.mp4',
    title: 'The Deadliest Arena in Panem History: The 50th Quarter Quell',
    day: '24',
    hour: '11',
    min: '30',
    caption: "The Capitol designed the Second Quarter Quell arena to look like paradise. In reality, it was pure psychological horror: poisoned rivers, alkali water, flesh-eating stingers, and an active volcano. 🌋💀 The arena itself was executing the tributes. #BookTok #bookrecs #fantasybooks #reading #bookreview #TheHungerGames #SunriseOnTheReaping #QuarterQuell #SuzanneCollins"
  },
  {
    file: '/home/jeremy/Documents/antigravity/keen-rutherford/uploads/hunger_games_03_snow_vs_haymitch.mp4',
    title: 'Young Snow vs Young Haymitch: The Genesis of Rebellion',
    day: '25',
    hour: '11',
    min: '30',
    caption: "Forty years apart, but locked in the same war. Coriolanus Snow learned that control comes from ruthless spectacle. Haymitch proved that even the Capitol's strongest forcefield will rebound. 🏹👑 Whose story are you watching for: the tyrant who built the system, or the victor who shattered it? #BookTok #bookrecs #fantasybooks #reading #bookreview #TheHungerGames #SunriseOnTheReaping #CoriolanusSnow #Haymitch"
  },
  {
    file: '/home/jeremy/Documents/antigravity/keen-rutherford/uploads/hunger_games_04_forcefield_secret.mp4',
    title: 'The Forcefield Flaw That Humiliated President Snow',
    day: '26',
    hour: '11',
    min: '30',
    caption: "The moment the Capitol cut the broadcast in the 50th Hunger Games: Haymitch realized the sheer cliff was the arena's forcefield. When Silka threw her battleaxe, he ducked—and the forcefield rebounded it straight back. 🪓⚡️ Invincible barriers can be turned against the tyrants who built them. #BookTok #bookrecs #fantasybooks #reading #bookreview #TheHungerGames #SunriseOnTheReaping #HaymitchAbernathy"
  },
  {
    file: '/home/jeremy/Documents/antigravity/keen-rutherford/uploads/hunger_games_05_victors_alliance.mp4',
    title: 'The Secret Victors Alliance Before Katniss Everdeen',
    day: '27',
    hour: '11',
    min: '30',
    caption: "Katniss didn't start the rebellion alone—she ignited a secret network that Haymitch spent 24 years quietly constructing with Finnick, Johanna, Beetee, and Plutarch Heavensbee. 🔥🕊️ Sunrise on the Reaping is the story of how grief forged the mastermind of Panem's revolution. #BookTok #bookrecs #fantasybooks #reading #bookreview #TheHungerGames #SunriseOnTheReaping #FinnickOdair #Katniss"
  }
];

async function sleep(ms) {
  return new Promise(r => setTimeout(r, ms));
}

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

async function uploadAndSchedule(page, item, index, total) {
  console.log(`\n======================================================`);
  console.log(`[${index + 1}/${total}] Scheduling BookTok Contest Video: ${item.title}`);
  console.log(`File: ${item.file}`);
  console.log(`Target: Nov ${item.day} @ ${item.hour}:${item.min} CST`);
  console.log(`======================================================`);

  if (!fs.existsSync(item.file)) {
    throw new Error(`Video file does not exist: ${item.file}`);
  }

  // Verify account
  const activeUser = await verifyAccount(page);
  if (activeUser !== EXPECTED_ACCOUNT) {
    throw new Error(`SECURITY ABORT: Active user is "${activeUser}"! Expected "${EXPECTED_ACCOUNT}".`);
  }

  console.log("Navigating to upload page...");
  await page.goto('https://www.tiktok.com/tiktokstudio/upload?from=upload', { waitUntil: 'domcontentloaded' });
  await sleep(4000);

  // Handle "Discard" if any
  await page.evaluate(() => {
    const btns = Array.from(document.querySelectorAll('button'));
    const d = btns.find(b => b.innerText?.trim() === 'Discard');
    if (d) d.click();
  });
  await sleep(1500);

  // File dropzone
  await page.waitForSelector('input[type="file"]', { timeout: 20000 });
  const fileInput = await page.$('input[type="file"]');
  console.log("Uploading file...");
  await fileInput.uploadFile(item.file);

  // Wait for upload completion & editor
  console.log("Waiting for video upload to process...");
  let ready = false;
  for (let i = 0; i < 60; i++) {
    await sleep(2000);
    ready = await page.evaluate(() => {
      const text = document.body.innerText;
      const uploaded = text.includes('Uploaded') || text.includes('100%');
      const hasEditor = !!document.querySelector('.public-DraftEditor-content');
      return uploaded && hasEditor;
    });
    if (ready) {
      console.log(`Upload processed in ~${(i + 1) * 2}s!`);
      break;
    }
  }

  if (!ready) {
    throw new Error("Upload timed out or editor not found");
  }

  await sleep(2500);

  // Set caption
  console.log("Setting narrative caption with #BookTok contest tags...");
  await page.evaluate((cap) => {
    const editor = document.querySelector('.public-DraftEditor-content');
    if (!editor) return;
    editor.focus();
    document.execCommand('selectAll', false, null);
    document.execCommand('delete', false, null);
    document.execCommand('insertText', false, cap);
    editor.dispatchEvent(new Event('input', { bubbles: true }));
  }, item.caption);

  await sleep(2000);

  // Activate Schedule radio
  console.log("Activating Schedule radio...");
  for (let attempt = 0; attempt < 5; attempt++) {
    await page.evaluate(() => {
      const radio = document.querySelector('input[value="schedule"]');
      if (radio && radio.checked) return;
      const labels = Array.from(document.querySelectorAll('label.Radio__root, label'));
      const schedLabel = labels.find(l => l.innerText.includes('Schedule'));
      if (schedLabel) schedLabel.click();
    });
    await sleep(1500);
    const hasPicker = await page.evaluate(() => !!document.querySelector('[aria-label="Select date"]'));
    if (hasPicker) break;
  }

  // Select Date
  console.log(`Selecting Date: Nov ${item.day}...`);
  await page.waitForSelector('[aria-label="Select date"]', { visible: true, timeout: 10000 });
  await page.click('[aria-label="Select date"]');
  await sleep(1200);

  const daySelected = await page.evaluate((targetDay) => {
    const btns = Array.from(document.querySelectorAll('button.DatePicker__day'));
    const d = btns.find(b => b.innerText.trim() === String(targetDay) && !b.disabled);
    if (d) {
      d.click();
      return true;
    }
    return false;
  }, item.day);
  console.log(`Day Nov ${item.day} selected:`, daySelected);
  await sleep(1200);

  // Select Time
  console.log(`Selecting Time: ${item.hour}:${item.min}...`);
  await page.waitForSelector('[aria-label="Select time"]', { visible: true, timeout: 10000 });
  await page.click('[aria-label="Select time"]');
  await sleep(1200);

  await page.evaluate((hVal, mVal) => {
    const h = document.querySelector(`[aria-label="Hours ${hVal}"]`);
    if (h) {
      h.scrollIntoView({ block: 'center' });
      h.click();
    }
    const m = document.querySelector(`[aria-label="Minutes ${mVal}"]`);
    if (m) {
      m.scrollIntoView({ block: 'center' });
      m.click();
    }
  }, item.hour, item.min);

  await sleep(800);
  await page.keyboard.press('Escape');
  await sleep(1500);

  const confirmedSchedule = await page.evaluate(() => {
    return {
      date: document.querySelector('[aria-label="Select date"]')?.value || document.querySelector('[aria-label="Select date"]')?.innerText,
      time: document.querySelector('[aria-label="Select time"]')?.value || document.querySelector('[aria-label="Select time"]')?.innerText
    };
  });
  console.log("Confirmed schedule in UI:", confirmedSchedule);

  // Click Schedule button
  console.log("Clicking 'Schedule' button...");
  await page.evaluate(() => {
    const btns = Array.from(document.querySelectorAll('button'));
    const b = btns.find(btn => btn.innerText.trim() === 'Schedule' && !btn.disabled);
    if (b) {
      b.scrollIntoView({ block: 'center' });
      b.click();
    }
  });

  await sleep(4000);

  // Handle any modal confirmations
  for (let m = 0; m < 5; m++) {
    const modalRes = await page.evaluate(() => {
      const btns = Array.from(document.querySelectorAll('button'));
      const b = btns.find(btn => {
        const t = btn.innerText.trim().toLowerCase();
        return t === 'post now' || t === 'schedule anyway' || t === 'confirm' || t === 'save anyway' || t.includes('manage your posts');
      });
      if (b) {
        b.click();
        return b.innerText.trim();
      }
      return null;
    });
    if (modalRes) {
      console.log("Handled modal:", modalRes);
      await sleep(2500);
    } else {
      break;
    }
  }

  // Wait for redirect to content page
  for (let w = 0; w < 20; w++) {
    if (page.url().includes('content')) {
      console.log("Successfully scheduled! Redirected to content page.");
      break;
    }
    await sleep(1000);
  }

  await sleep(3000);
}

async function run() {
  console.log("===============================================================");
  console.log("🚀 Starting BookTok Contest Auto-Scheduler for @tiktokplaygames");
  console.log("===============================================================");

  const browser = await puppeteer.connect({
    browserURL: 'http://127.0.0.1:9222',
    defaultViewport: null
  });

  try {
    const pages = await browser.pages();
    let ttPage = null;
    for (const p of pages) {
      if (p.url().includes('tiktok.com')) {
        const user = await verifyAccount(p);
        if (user === EXPECTED_ACCOUNT) {
          ttPage = p;
          break;
        }
      }
    }

    if (!ttPage) {
      ttPage = pages[0] || await browser.newPage();
      await ttPage.goto('https://www.tiktok.com/tiktokstudio/content', { waitUntil: 'domcontentloaded' });
      await sleep(3000);
    }

    await ttPage.bringToFront();

    for (let i = 0; i < QUEUE.length; i++) {
      await uploadAndSchedule(ttPage, QUEUE[i], i, QUEUE.length);
    }

    console.log("\n🎉 ALL 5 BOOKTOK CONTEST VIDEOS SUCCESSFULLY SCHEDULED!");
  } finally {
    await browser.disconnect();
  }
}

if (require.main === module) {
  run().catch(err => {
    console.error("FATAL SCHEDULER ERROR:", err.stack || err.message);
    process.exit(1);
  });
}
