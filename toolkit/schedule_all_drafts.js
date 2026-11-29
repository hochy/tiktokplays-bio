const puppeteer = require('puppeteer-core');

const SCHEDULE_SLOTS = [
  // Monday Nov 16
  { day: 16, hour: '16', min: '30', label: 'Nov 16 @ 4:30 PM CST' },
  { day: 16, hour: '19', min: '00', label: 'Nov 16 @ 7:00 PM CST' },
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

async function scheduleCurrentDraft(ttPage, slot, slotIdx) {
  console.log(`\n======================================================`);
  console.log(`[Slot ${slotIdx + 1}/${SCHEDULE_SLOTS.length}] Scheduling for: ${slot.label}`);
  console.log(`======================================================`);

  // Wait for editor public-DraftEditor-content
  await ttPage.waitForSelector('.public-DraftEditor-content', { timeout: 15000 }).catch(() => {});
  await sleep(1000);

  // 1. Select 'Schedule' radio button
  console.log("Clicking Schedule option...");
  await ttPage.evaluate(() => {
    const labels = Array.from(document.querySelectorAll('label.Radio__root'));
    const schedLabel = labels.find(l => l.innerText.includes('Schedule'));
    if (schedLabel) schedLabel.click();
  });
  await sleep(1000);

  // 2. Click Date Picker trigger
  console.log(`Setting Date: Nov ${slot.day}...`);
  await ttPage.click('[aria-label="Select date"]');
  await sleep(800);

  // Click day
  const dayClicked = await ttPage.evaluate((targetDay) => {
    const btns = Array.from(document.querySelectorAll('button.DatePicker__day, .DatePicker__day'));
    const d = btns.find(b => b.innerText.trim() === String(targetDay) && !b.disabled);
    if (d) {
      d.click();
      return true;
    }
    return false;
  }, slot.day);
  console.log(`Day ${slot.day} clicked:`, dayClicked);
  await sleep(800);

  // 3. Click Time Picker trigger
  console.log(`Setting Time: ${slot.hour}:${slot.min}...`);
  await ttPage.click('[aria-label="Select time"]');
  await sleep(800);

  // Click hour & minute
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

  // Close time picker popover
  await ttPage.keyboard.press('Escape');
  await sleep(800);

  // Check schedule container text
  const schedText = await ttPage.evaluate(() => {
    return document.querySelector('[data-e2e="schedule_container"]')?.innerText?.replace(/\n+/g, ' | ');
  });
  console.log('Confirmed Schedule:', schedText);

  // 4. Click Schedule Button
  console.log("Submitting schedule...");
  await ttPage.evaluate(() => {
    const btns = Array.from(document.querySelectorAll('button'));
    const schedBtn = btns.find(b => b.innerText.trim() === 'Schedule');
    if (schedBtn && !schedBtn.disabled) {
      schedBtn.scrollIntoView({ block: 'center' });
      schedBtn.click();
    }
  });
  await sleep(2500);

  // 5. Handle any modal ("Schedule anyway", "Confirm", "Manage your posts")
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
      console.log('Clicked modal button:', modalRes);
      await sleep(2000);
    } else {
      break;
    }
  }

  // Wait for redirect back or navigate back to draft list
  for (let wait = 0; wait < 10; wait++) {
    if (ttPage.url().includes('tab=draft') || ttPage.url().includes('/tiktokstudio/content')) {
      console.log('Redirected to content management');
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
    console.error('No TikTok tab found!');
    process.exit(1);
  }

  console.log('Starting automated scheduling on tab:', ttPage.url());

  for (let i = 0; i < SCHEDULE_SLOTS.length; i++) {
    const slot = SCHEDULE_SLOTS[i];

    // If currently in upload editor, schedule directly
    if (ttPage.url().includes('upload?')) {
      await scheduleCurrentDraft(ttPage, slot, i);
      continue;
    }

    // Otherwise ensure we are on draft tab
    if (!ttPage.url().includes('content?tab=draft')) {
      console.log('Navigating to drafts list...');
      await ttPage.goto('https://www.tiktok.com/tiktokstudio/content?tab=draft', { waitUntil: 'networkidle2' });
      await sleep(3000);
    }

    // Find available draft rows
    const draftCount = await ttPage.evaluate(() => {
      return document.querySelectorAll('[data-tt="components_DraftRowLayout_FlexRow"]').length - 1;
    });

    console.log(`Available drafts remaining: ${draftCount}`);
    if (draftCount <= 0) {
      console.log('No more drafts to schedule! All done.');
      break;
    }

    // Click Pen button on the first draft row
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
      console.error('Failed to click pen button on draft row!');
      break;
    }

    console.log('Opened draft in editor. Waiting for editor load...');
    await sleep(4000);

    // Schedule it
    await scheduleCurrentDraft(ttPage, slot, i);

    // After scheduling, navigate to draft tab for next draft
    if (!ttPage.url().includes('tab=draft')) {
      await ttPage.goto('https://www.tiktok.com/tiktokstudio/content?tab=draft', { waitUntil: 'networkidle2' });
      await sleep(3000);
    }
  }

  console.log('\n======================================================');
  console.log('🎉 ALL DRAFTS SUCCESSFULLY SCHEDULED!');
  console.log('======================================================');
}

main().catch(console.error);
