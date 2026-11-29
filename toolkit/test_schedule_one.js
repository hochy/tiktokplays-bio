const puppeteer = require('puppeteer-core');

async function sleep(ms) {
  return new Promise(r => setTimeout(r, ms));
}

async function run() {
  const browser = await puppeteer.connect({ browserURL: 'http://127.0.0.1:9222', defaultViewport: null });
  const pages = await browser.pages();
  const ttPage = pages.find(p => p.url().includes('tiktok.com'));

  if (!ttPage) {
    console.error("No TikTok page found!");
    process.exit(1);
  }

  console.log("Current URL:", ttPage.url());

  // Ensure on drafts list
  if (!ttPage.url().includes('tab=draft')) {
    console.log("Navigating to drafts list...");
    await ttPage.goto('https://www.tiktok.com/tiktokstudio/content?tab=draft', { waitUntil: 'domcontentloaded' });
    await sleep(3000);
  }

  // Click Pen on Row 1
  console.log("Clicking Pen on Row 1...");
  const clicked = await ttPage.evaluate(() => {
    const row = document.querySelectorAll('[data-tt="components_DraftRowLayout_FlexRow"]')[1];
    if (!row) return false;
    const pen = row.querySelector('[data-icon="Pen"]')?.closest('button') || row.querySelector('button');
    if (pen) {
      pen.click();
      return true;
    }
    return false;
  });

  if (!clicked) {
    throw new Error("Could not find pen button on row 1");
  }

  console.log("Waiting for editor to mount...");
  await ttPage.waitForSelector('.public-DraftEditor-content', { visible: true, timeout: 30000 });
  await sleep(2500);

  console.log("Activating Schedule radio...");
  for (let i = 0; i < 5; i++) {
    const ready = await ttPage.evaluate(() => {
      const radio = document.querySelector('input[value="schedule"]');
      if (radio && radio.checked) return true;
      const schedLabel = Array.from(document.querySelectorAll('label.Radio__root')).find(l => l.innerText.includes('Schedule'));
      if (schedLabel) {
        schedLabel.click();
        return true;
      }
      return false;
    });
    await sleep(1500);
    const hasPicker = await ttPage.evaluate(() => !!document.querySelector('[aria-label="Select date"]'));
    if (hasPicker) {
      console.log("Date picker is ready!");
      break;
    }
    console.log("Waiting for date picker...");
  }

  // Set Date to Nov 16
  console.log("Selecting date: 16...");
  await ttPage.waitForSelector('[aria-label="Select date"]', { visible: true, timeout: 5000 });
  await ttPage.click('[aria-label="Select date"]');
  await sleep(1000);

  const dayClicked = await ttPage.evaluate(() => {
    const btns = Array.from(document.querySelectorAll('button.DatePicker__day, .DatePicker__day'));
    const d = btns.find(b => b.innerText.trim() === '16' && !b.disabled);
    if (d) {
      d.click();
      return true;
    }
    return false;
  });
  console.log("Day 16 clicked:", dayClicked);
  await sleep(1000);

  // Set Time to 21:30
  console.log("Selecting time: 21:30...");
  await ttPage.waitForSelector('[aria-label="Select time"]', { visible: true, timeout: 5000 });
  await ttPage.click('[aria-label="Select time"]');
  await sleep(1000);

  await ttPage.evaluate(() => {
    const h = document.querySelector('[aria-label="Hours 21"]');
    if (h) {
      h.scrollIntoView({ block: 'center' });
      h.click();
    }
    const m = document.querySelector('[aria-label="Minutes 30"]');
    if (m) {
      m.scrollIntoView({ block: 'center' });
      m.click();
    }
  });
  await sleep(800);

  await ttPage.keyboard.press('Escape');
  await sleep(1000);

  const schedText = await ttPage.evaluate(() => {
    return document.querySelector('[data-e2e="schedule_container"]')?.innerText?.replace(/\n+/g, ' | ');
  });
  console.log("UI Schedule text:", schedText);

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

  // Handle confirmation modal
  for (let m = 0; m < 3; m++) {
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
      console.log("Handled modal:", modalRes);
      await sleep(2500);
    } else {
      break;
    }
  }

  // Wait for return to list
  for (let w = 0; w < 10; w++) {
    if (ttPage.url().includes('content')) {
      console.log("Returned to content page:", ttPage.url());
      break;
    }
    await sleep(1000);
  }

  await sleep(2000);
  console.log("Test finished successfully!");
  await browser.disconnect();
}

run().catch(console.error);
