const puppeteer = require('puppeteer-core');

async function run() {
  const browser = await puppeteer.connect({ browserURL: 'http://127.0.0.1:9222', defaultViewport: null });
  const pages = await browser.pages();
  const ttPage = pages.find(p => p.url().includes('tiktok.com'));
  
  if (!ttPage.url().includes('upload?')) {
    await ttPage.goto('https://www.tiktok.com/tiktokstudio/content?tab=draft', { waitUntil: 'networkidle2' });
    await new Promise(r => setTimeout(r, 2000));
    
    // Find pen button
    await ttPage.evaluate(() => {
      const rows = Array.from(document.querySelectorAll('[data-tt="components_DraftRowLayout_FlexRow"]')).slice(1);
      if (rows[0]) {
        const pen = rows[0].querySelector('button');
        if (pen) pen.click();
      }
    });
    console.log('Clicked Pen on first draft');
    await new Promise(r => setTimeout(r, 5000));
  }
  
  console.log('Current URL in editor:', ttPage.url());

  // Click Schedule radio
  const schedClicked = await ttPage.evaluate(() => {
    const sched = document.querySelector('input[value="schedule"]');
    if (sched) {
      sched.click();
      if (sched.closest('label')) sched.closest('label').click();
      return true;
    }
    return false;
  });
  console.log('Schedule radio clicked:', schedClicked);
  await new Promise(r => setTimeout(r, 1500));

  // Inspect schedule container
  const schedInfo = await ttPage.evaluate(() => {
    const c = document.querySelector('[data-e2e="schedule_container"]');
    const dTrigger = document.querySelector('[aria-label="Select date"]');
    const tTrigger = document.querySelector('[aria-label="Select time"]');
    return {
      containerText: c ? c.innerText.replace(/\n+/g, ' | ') : null,
      dTriggerHTML: dTrigger ? dTrigger.outerHTML : null,
      tTriggerHTML: tTrigger ? tTrigger.outerHTML : null
    };
  });
  console.log('Schedule Info:', JSON.stringify(schedInfo, null, 2));
}

run().catch(console.error);
