const puppeteer = require('puppeteer-core');

const SLOTS = [
  // Tuesday Nov 17
  { day: 17, hour: '15', min: '30', label: 'Nov 17 @ 3:30 PM CST' },
  { day: 17, hour: '19', min: '00', label: 'Nov 17 @ 7:00 PM CST' },
  { day: 17, hour: '21', min: '30', label: 'Nov 17 @ 9:30 PM CST' },

  // Wednesday Nov 18
  { day: 18, hour: '11', min: '30', label: 'Nov 18 @ 11:30 AM CST' },
  { day: 18, hour: '15', min: '30', label: 'Nov 18 @ 3:30 PM CST' },
  { day: 18, hour: '19', min: '00', label: 'Nov 18 @ 7:00 PM CST' },
  { day: 18, hour: '21', min: '30', label: 'Nov 18 @ 9:30 PM CST' },

  // Thursday Nov 19
  { day: 19, hour: '11', min: '30', label: 'Nov 19 @ 11:30 AM CST' },
  { day: 19, hour: '15', min: '30', label: 'Nov 19 @ 3:30 PM CST' },
  { day: 19, hour: '19', min: '00', label: 'Nov 19 @ 7:00 PM CST' },
  { day: 19, hour: '21', min: '30', label: 'Nov 19 @ 9:30 PM CST' },

  // Friday Nov 20
  { day: 20, hour: '11', min: '30', label: 'Nov 20 @ 11:30 AM CST' },
  { day: 20, hour: '15', min: '30', label: 'Nov 20 @ 3:30 PM CST' },
  { day: 20, hour: '19', min: '00', label: 'Nov 20 @ 7:00 PM CST' },
  { day: 20, hour: '21', min: '30', label: 'Nov 20 @ 9:30 PM CST' }
];

async function sleep(ms) {
  return new Promise(r => setTimeout(r, ms));
}

async function scheduleDraft(ttPage, slot, index, total) {
  console.log(`\n======================================================`);
  console.log(`[${index + 1}/${total}] Scheduling for: ${slot.label}`);
  console.log(`======================================================`);

  // Ensure on drafts tab
  if (!ttPage.url().includes('tab=draft')) {
    console.log("Navigating to Drafts tab...");
    await ttPage.goto('https://www.tiktok.com/tiktokstudio/content?tab=draft', { waitUntil: 'domcontentloaded' });
    await sleep(3500);
  }

  // Open first draft in table
  console.log("Opening first draft...");
  const opened = await ttPage.evaluate(() => {
    const row = document.querySelectorAll('[data-tt="components_DraftRowLayout_FlexRow"]')[1];
    if (!row) return false;
    const pen = row.querySelector('[data-icon="Pen"]')?.closest('button') || row.querySelector('button');
    if (pen) {
      pen.click();
      return true;
    }
    return false;
  });

  if (!opened) {
    throw new Error("Could not find pen button for row 1");
  }

  // Wait for editor
  console.log("Waiting for editor to mount...");
  await ttPage.waitForSelector('.public-DraftEditor-content', { visible: true, timeout: 35000 });
  await sleep(2500);

  // Activate Schedule radio
  console.log("Activating Schedule radio...");
  for (let attempt = 0; attempt < 5; attempt++) {
    await ttPage.evaluate(() => {
      const radio = document.querySelector('input[value="schedule"]');
      if (radio && radio.checked) return;
      const schedLabel = Array.from(document.querySelectorAll('label.Radio__root')).find(l => l.innerText.includes('Schedule'));
      if (schedLabel) schedLabel.click();
    });
    await sleep(1500);
    const hasPicker = await ttPage.evaluate(() => !!document.querySelector('[aria-label="Select date"]'));
    if (hasPicker) break;
  }

  // Set Date
  console.log(`Selecting Date: Nov ${slot.day}...`);
  await ttPage.waitForSelector('[aria-label="Select date"]', { visible: true, timeout: 8000 });
  await ttPage.click('[aria-label="Select date"]');
  await sleep(1000);

  const dayClicked = await ttPage.evaluate((targetDay) => {
    const btns = Array.from(document.querySelectorAll('button.DatePicker__day, .DatePicker__day'));
    const d = btns.find(b => b.innerText.trim() === String(targetDay) && !b.disabled);
    if (d) {
      d.click();
      return true;
    }
    return false;
  }, slot.day);
  console.log(`Day Nov ${slot.day} clicked:`, dayClicked);
  await sleep(1000);

  // Set Time
  console.log(`Selecting Time: ${slot.hour}:${slot.min}...`);
  await ttPage.waitForSelector('[aria-label="Select time"]', { visible: true, timeout: 8000 });
  await ttPage.click('[aria-label="Select time"]');
  await sleep(1000);

  await ttPage.evaluate((hVal, mVal) => {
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
  }, slot.hour, slot.min);
  await sleep(800);

  await ttPage.keyboard.press('Escape');
  await sleep(1000);

  const schedSummary = await ttPage.evaluate(() => {
    return document.querySelector('[data-e2e="schedule_container"]')?.innerText?.replace(/\n+/g, ' | ');
  });
  console.log("Confirmed schedule in UI:", schedSummary);

  // Click Schedule button
  console.log("Clicking 'Schedule' button...");
  await ttPage.evaluate(() => {
    const btns = Array.from(document.querySelectorAll('button'));
    const b = btns.find(btn => btn.innerText.trim() === 'Schedule' && !btn.disabled);
    if (b) {
      b.scrollIntoView({ block: 'center' });
      b.click();
    }
  });
  await sleep(3500);

  // Check and click any modal confirmation
  for (let m = 0; m < 5; m++) {
    const modalRes = await ttPage.evaluate(() => {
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

  // Wait for return to content / draft list
  for (let w = 0; w < 15; w++) {
    if (ttPage.url().includes('content')) {
      console.log("Draft successfully scheduled! Returned to:", ttPage.url());
      break;
    }
    await sleep(1000);
  }

  // Navigate explicitly back to drafts list for next iteration
  if (!ttPage.url().includes('tab=draft')) {
    await ttPage.goto('https://www.tiktok.com/tiktokstudio/content?tab=draft', { waitUntil: 'domcontentloaded' });
    await sleep(3000);
  } else {
    await sleep(2500);
  }
}

async function main() {
  const browser = await puppeteer.connect({ browserURL: 'http://127.0.0.1:9222', defaultViewport: null });
  const pages = await browser.pages();
  const ttPage = pages.find(p => p.url().includes('tiktok.com'));

  if (!ttPage) {
    console.error("No TikTok page found!");
    process.exit(1);
  }

  console.log("Connected to TikTok Studio tab. Starting 15 draft scheduling sequence...");

  for (let i = 0; i < SLOTS.length; i++) {
    const slot = SLOTS[i];
    try {
      await scheduleDraft(ttPage, slot, i, SLOTS.length);
    } catch (err) {
      console.error(`Error on slot ${i + 1} (${slot.label}):`, err.message);
      // Try to recover to drafts list
      try {
        await ttPage.goto('https://www.tiktok.com/tiktokstudio/content?tab=draft', { waitUntil: 'domcontentloaded' });
        await sleep(4000);
      } catch (e) {}
    }
  }

  console.log("\n======================================================");
  console.log("🎉 ALL 15 REMAINING DRAFTS PROCESSED!");
  console.log("======================================================");

  // Check final draft count
  const finalDraftCount = await ttPage.evaluate(() => {
    const el = Array.from(document.querySelectorAll('*')).find(e => e.innerText && e.innerText.trim().startsWith('Drafts '));
    return el ? el.innerText.trim() : 'Unknown';
  });
  console.log("Final Drafts Count:", finalDraftCount);

  await browser.disconnect();
}

main().catch(err => {
  console.error("Fatal error:", err);
  process.exit(1);
});
