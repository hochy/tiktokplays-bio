const puppeteer = require('puppeteer-core');

const REMAINING_SLOTS = [
  // Monday Nov 16
  { day: 16, hour: '21', min: '30', label: 'Nov 16 @ 9:30 PM CST' },
  // Tuesday Nov 17
  { day: 17, hour: '11', min: '30', label: 'Nov 17 @ 11:30 AM CST' },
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
  { day: 20, hour: '21', min: '30', label: 'Nov 20 @ 9:30 PM CST' },
  // Saturday Nov 21
  { day: 21, hour: '11', min: '30', label: 'Nov 21 @ 11:30 AM CST' }
];

async function sleep(ms) {
  return new Promise(r => setTimeout(r, ms));
}

async function scheduleOne(ttPage, slot, slotIdx) {
  console.log(`\n======================================================`);
  console.log(`[Slot ${slotIdx + 1}/18] Scheduling for: ${slot.label}`);
  console.log(`======================================================`);

  // Wait for editor container
  await ttPage.waitForSelector('.public-DraftEditor-content', { timeout: 20000 });
  await sleep(1500);

  // 1. Ensure Schedule radio is active
  let pickerReady = false;
  for (let attempt = 0; attempt < 5; attempt++) {
    const isChecked = await ttPage.evaluate(() => {
      const radio = document.querySelector('input[value="schedule"]');
      if (radio && radio.checked) return true;
      const labels = Array.from(document.querySelectorAll('label.Radio__root'));
      const schedLabel = labels.find(l => l.innerText.includes('Schedule'));
      if (schedLabel) {
        schedLabel.click();
        return true;
      }
      return false;
    });

    await sleep(1500);
    const hasTrigger = await ttPage.evaluate(() => !!document.querySelector('[aria-label="Select date"]'));
    if (hasTrigger) {
      pickerReady = true;
      break;
    }
    console.log(`Waiting for date picker trigger (attempt ${attempt + 1})...`);
  }

  if (!pickerReady) {
    throw new Error('Failed to activate Schedule radio button');
  }

  // 2. Set Date
  console.log(`Setting Date: Nov ${slot.day}...`);
  await ttPage.waitForSelector('[aria-label="Select date"]', { visible: true, timeout: 5000 });
  await ttPage.click('[aria-label="Select date"]');
  await sleep(1000);

  const daySet = await ttPage.evaluate((targetDay) => {
    const btns = Array.from(document.querySelectorAll('button.DatePicker__day, .DatePicker__day'));
    const d = btns.find(b => b.innerText.trim() === String(targetDay) && !b.disabled);
    if (d) {
      d.click();
      return true;
    }
    return false;
  }, slot.day);
  console.log(`Day Nov ${slot.day} clicked: ${daySet}`);
  await sleep(1000);

  // 3. Set Time
  console.log(`Setting Time: ${slot.hour}:${slot.min}...`);
  await ttPage.waitForSelector('[aria-label="Select time"]', { visible: true, timeout: 5000 });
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

  // Close time picker
  await ttPage.keyboard.press('Escape');
  await sleep(1000);

  // Verify Schedule container display
  const confText = await ttPage.evaluate(() => {
    return document.querySelector('[data-e2e="schedule_container"]')?.innerText?.replace(/\n+/g, ' | ');
  });
  console.log(`Confirmed in UI: ${confText}`);

  // 4. Click Schedule Button
  console.log("Clicking 'Schedule' button...");
  await ttPage.evaluate(() => {
    const btns = Array.from(document.querySelectorAll('button'));
    const b = btns.find(btn => btn.innerText.trim() === 'Schedule');
    if (b && !b.disabled) {
      b.scrollIntoView({ block: 'center' });
      b.click();
    }
  });
  await sleep(3000);

  // 5. Handle any confirmation modals ("Schedule anyway", "Confirm", "Manage your posts")
  for (let m = 0; m < 5; m++) {
    const modalRes = await ttPage.evaluate(() => {
      const btns = Array.from(document.querySelectorAll('button'));
      const b = btns.find(btn => {
        const t = btn.innerText.trim().toLowerCase();
        return t === 'schedule anyway' || t === 'confirm' || t === 'save anyway' || t.includes('manage your posts');
      });
      if (b) {
        b.click();
        return b.innerText.trim();
      }
      return null;
    });
    if (modalRes) {
      console.log('Handled modal dialog:', modalRes);
      await sleep(2500);
    } else {
      break;
    }
  }

  // Wait for redirect to content list
  console.log("Waiting for redirect to content manager...");
  for (let w = 0; w < 15; w++) {
    if (ttPage.url().includes('tab=draft') || ttPage.url().includes('/tiktokstudio/content')) {
      console.log("Draft successfully scheduled and saved!");
      break;
    }
    await sleep(1000);
  }

  await sleep(2000);
}

async function main() {
  const browser = await puppeteer.connect({ browserURL: 'http://127.0.0.1:9222', defaultViewport: null });
  const pages = await browser.pages();
  const ttPage = pages.find(p => p.url().includes('tiktok.com'));

  if (!ttPage) {
    console.error("No TikTok page found!");
    process.exit(1);
  }

  console.log("Attached to tab:", ttPage.url());

  for (let i = 0; i < REMAINING_SLOTS.length; i++) {
    const slot = REMAINING_SLOTS[i];

    // If currently on an upload page, schedule that draft directly
    if (ttPage.url().includes('upload?')) {
      try {
        await scheduleOne(ttPage, slot, i);
      } catch (err) {
        console.error(`Error scheduling current draft for slot ${i + 1}:`, err.message);
      }
    }

    // Now navigate to Drafts tab if not there
    if (!ttPage.url().includes('content?tab=draft')) {
      console.log("Navigating to Drafts list...");
      await ttPage.goto('https://www.tiktok.com/tiktokstudio/content?tab=draft', { waitUntil: 'networkidle2' });
      await sleep(3500);
    }

    // Check remaining draft count
    const remainingCount = await ttPage.evaluate(() => {
      return document.querySelectorAll('[data-tt="components_DraftRowLayout_FlexRow"]').length - 1;
    });
    console.log(`Drafts remaining in list: ${remainingCount}`);

    if (remainingCount <= 0) {
      console.log("No more drafts remaining. All scheduled!");
      break;
    }

    // Click Pen on the first available draft row
    console.log("Opening next draft in editor...");
    const penClicked = await ttPage.evaluate(() => {
      const rows = Array.from(document.querySelectorAll('[data-tt="components_DraftRowLayout_FlexRow"]')).slice(1);
      if (rows[0]) {
        const pen = rows[0].querySelector('button');
        if (pen) {
          pen.click();
          return true;
        }
      }
      return false;
    });

    if (!penClicked) {
      console.error("Failed to find pen button!");
      break;
    }

    // Wait for editor to load
    await sleep(5000);

    // Schedule this draft
    try {
      await scheduleOne(ttPage, slot, i);
    } catch (err) {
      console.error(`Error scheduling slot ${i + 1}:`, err.message);
    }
  }

  console.log("\n======================================================");
  console.log("🎉 ALL REMAINING DRAFTS PROCESSED!");
  console.log("======================================================");

  // Disconnect cleanly so no lingering hooks
  await browser.disconnect();
}

main().catch(console.error);
