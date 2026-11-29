const puppeteer = require('puppeteer-core');
const path = require('path');

const QUEUE = [
  {
    file: '/home/jeremy/PhoneShare/tea_02_glicked_boxoffice.mp4',
    title: 'Entertainment Tea: Glicked Double Feature',
    day: '18',
    hour: '14',
    min: '30',
    caption: "Forget Barbenheimer—the year-end holiday box office just got hijacked by the most unhinged double feature in movie history: Glicked 💖⚔️ People wearing pink ballgowns to watch Roman gladiators get decapitated is peak cinema. Did you do the Glicked double feature, and which movie won for you? ☕️🍿 #EntertainmentTea #Glicked #WickedMovie #Gladiator2 #ArianaGrande #PaulMescal #BoxOffice #EntertainmentNews"
  },
  {
    file: '/home/jeremy/PhoneShare/tea_03_zendaya_holland.mp4',
    title: 'Entertainment Tea: Zendaya & Tom Holland Power Couple',
    day: '18',
    hour: '20',
    min: '00',
    caption: "Hollywood has a lot of celebrity couples, but nobody holds the global box office hostage quite like Zendaya and Tom Holland 🕷️👑 From sold-out West End theaters and Dune 2 to Christopher Nolan's secret new IMAX movie, their star power is unmatched. Are you more hyped for Christopher Nolan's secret movie or Spider-Man 4? Vote below ⬇️☕️ #EntertainmentTea #Zendaya #TomHolland #SpiderMan4 #ChristopherNolan #CelebrityCouples #PopCultureTea"
  },
  {
    file: '/home/jeremy/PhoneShare/hunger_games_03_snow_vs_haymitch.mp4',
    title: 'Hunger Games: Snow vs Haymitch Parallels',
    day: '18',
    hour: '12',
    min: '30',
    caption: "Forty years apart, but locked in the same war. Coriolanus Snow learned that control comes from ruthless spectacle. Haymitch Abernathy proved that even the Capitol's strongest forcefield will rebound. ⚡️🕊️ When Sunrise on the Reaping hits theaters, whose story are you watching for: the tyrant who built the system, or the victor who shattered it? #CountdownToTheHungerGames #TheHungerGames #SunriseOnTheReaping #CoriolanusSnow #HaymitchAbernathy #BalladOfSongbirdsAndSnakes @hungergamesofficial"
  }
];

async function sleep(ms) {
  return new Promise(r => setTimeout(r, ms));
}

async function uploadAndSchedule(page, item, index, total) {
  console.log(`\n======================================================`);
  console.log(`[${index + 1}/${total}] Scheduling: ${item.title}`);
  console.log(`File: ${item.file}`);
  console.log(`Target: Nov ${item.day} @ ${item.hour}:${item.min} CST`);
  console.log(`======================================================`);

  console.log("Navigating to upload page...");
  await page.goto('https://www.tiktok.com/tiktokstudio/upload?from=upload', { waitUntil: 'domcontentloaded' });
  await sleep(3500);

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

  await sleep(2000);

  // Set caption
  console.log("Setting caption...");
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
  const browser = await puppeteer.connect({ browserURL: 'http://127.0.0.1:9222', defaultViewport: null });
  const pages = await browser.pages();
  const page = pages.find(p => p.url().includes('tiktok.com'));
  if (!page) {
    throw new Error("No TikTok Studio page found");
  }

  for (let i = 0; i < QUEUE.length; i++) {
    await uploadAndSchedule(page, QUEUE[i], i, QUEUE.length);
  }

  console.log("\n======================================================");
  console.log("🎉 ALL VIDEOS SUCCESSFULLY SCHEDULED!");
  console.log("======================================================");

  await browser.disconnect();
}

run().catch(err => {
  console.error("Fatal scheduling error:", err);
  process.exit(1);
});
