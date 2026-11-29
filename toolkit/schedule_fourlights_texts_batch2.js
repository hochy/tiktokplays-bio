const puppeteer = require('puppeteer-core');
const fs = require('fs');

const QUEUE = [
  {
    id: "texts_08",
    file: "/tmp/texts_08_hoa_lawn_caliper_fine.mp4",
    title: "HOA Lawn Caliper Fine Drama",
    day: "29",
    hour: "16",
    min: "00",
    caption: "When the HOA president pulls out vernier calipers on your lawn on Thanksgiving weekend... 📏🌿 You measure the distance to the courtroom. Drop your worst HOA horror story below! 👇 #texts #textstory #drama #hoa #pettyrevenge #storytime"
  },
  {
    id: "texts_09",
    file: "/tmp/texts_09_friend_wedding_photo_demands.mp4",
    title: "Friend Wedding Photo Demands",
    day: "30",
    hour: "16",
    min: "00",
    caption: "Demanding 40 hours of free wedding photography and then complaining about the lens selection? 📸👰 Some friendships don't survive wedding planning. Would you have showed up? ☕️ #texts #textstory #weddingdrama #choosingbeggars #storytime #drama"
  },
  {
    id: "texts_10",
    file: "/tmp/texts_10_babysitter_fridge_pantry_dock.mp4",
    title: "Babysitter Fridge Pantry Dock",
    day: "01",
    hour: "16",
    min: "00",
    caption: "Docking the babysitter's pay for eating a string cheese and drinking a sparkling water while watching three toddlers?! 🧀👶 The audacity is out of control. Who was right here? 👀 #texts #textstory #babysitter #entitledparents #drama #audacity"
  },
  {
    id: "texts_11",
    file: "/tmp/texts_11_wedding_cake_cutting_ambush.mp4",
    title: "Wedding Cake Cutting Ambush",
    day: "02",
    hour: "16",
    min: "00",
    caption: "Cutting into the wedding cake before the bride and groom even arrived at the reception hall?! 🎂😱 The mother-in-law defense: 'I got hungry.' What would you have done?! 🍰👀 #texts #textstory #weddingdrama #motherinlaw #cakegate #storytime"
  },
  {
    id: "texts_12",
    file: "/tmp/texts_12_boss_vacation_laptop_emergency.mp4",
    title: "Boss Vacation Laptop Emergency",
    day: "03",
    hour: "16",
    min: "00",
    caption: "Boss demanded I log into Zoom from a mountain cabin with no wifi during approved bereavement leave. 🏔️💻 Malicious compliance hit him right on the quarterly presentation. #texts #textstory #workplacedrama #badboss #maliciouscompliance #storytime"
  },
  {
    id: "texts_13",
    file: "/tmp/texts_13_first_class_luggage_squatter.mp4",
    title: "First Class Luggage Squatter",
    day: "04",
    hour: "16",
    min: "00",
    caption: "Row 32 passenger shoved three oversized duffels into row 1 overhead bins and told first class passengers to check their bags. ✈️🧳 The flight purser had other plans. #texts #textstory #airplanetravel #entitledpeople #karmainstant #storytime"
  }
];

async function sleep(ms) {
  return new Promise(r => setTimeout(r, ms));
}

async function uploadAndSchedule(page, item, index, total) {
  console.log(`\n======================================================`);
  console.log(`[${index + 1}/${total}] Scheduling: ${item.title} (${item.id})`);
  console.log(`File: ${item.file}`);
  console.log(`Target: Target Day ${item.day} @ ${item.hour}:${item.min} CST`);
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
  console.log(`Selecting Date: Day ${item.day}...`);
  await page.waitForSelector('[aria-label="Select date"]', { visible: true, timeout: 10000 });
  await page.click('[aria-label="Select date"]');
  await sleep(1200);

  const daySelected = await page.evaluate((targetDay) => {
    const targetInt = parseInt(targetDay, 10);
    const btns = Array.from(document.querySelectorAll('button.DatePicker__day'));
    const d = btns.find(b => parseInt(b.innerText.trim(), 10) === targetInt && !b.disabled);
    if (d) {
      d.click();
      return true;
    }
    return false;
  }, item.day);
  console.log(`Day ${item.day} selected:`, daySelected);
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

  // Handle modal confirmations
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

module.exports = { QUEUE, uploadAndSchedule };
