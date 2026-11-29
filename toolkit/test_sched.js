const puppeteer = require('puppeteer-core');

async function test() {
  const browser = await puppeteer.connect({ browserURL: 'http://127.0.0.1:9222', defaultViewport: null });
  const pages = await browser.pages();
  const ttPage = pages.find(p => p.url().includes('tiktok.com'));
  console.log('Connected to:', ttPage.url());
  
  if (ttPage.url().includes('content?tab=draft')) {
    const pen = await ttPage.$('[data-tt="components_DraftRowLayout_FlexRow"] button');
    if (pen) {
      await pen.click();
      console.log('Clicked Pen on draft 0');
      await new Promise(r => setTimeout(r, 4000));
    }
  }

  // Find Schedule radio
  const schedRadio = await ttPage.evaluate(() => {
    const radios = Array.from(document.querySelectorAll('input[type="radio"], [role="radio"]'));
    const sched = radios.find(r => r.value === 'schedule' || (r.parentElement && r.parentElement.innerText.includes('Schedule')));
    if (sched) {
      sched.click();
      return 'Clicked Schedule radio via input';
    }
    const all = Array.from(document.querySelectorAll('*'));
    const textEl = all.find(e => e.children.length === 0 && e.innerText.trim() === 'Schedule');
    if (textEl) {
      textEl.click();
      return 'Clicked Schedule text';
    }
    return 'Not found';
  });
  console.log('Schedule radio:', schedRadio);
  await new Promise(r => setTimeout(r, 1500));

  // Inspect pickers
  const pickers = await ttPage.evaluate(() => {
    const dateTrigger = document.querySelector('[aria-label="Select date"], .scheduled-picker input');
    const timeTrigger = document.querySelector('[aria-label="Select time"], .TimePicker__column');
    return {
      hasDateTrigger: !!dateTrigger,
      dateTriggerHTML: dateTrigger ? dateTrigger.outerHTML : null,
      hasTimeTrigger: !!timeTrigger,
      timeTriggerHTML: timeTrigger ? timeTrigger.outerHTML : null,
      scheduledContainerHTML: document.querySelector('[data-e2e="schedule_container"], div[class*="scheduled-container"]') ? document.querySelector('[data-e2e="schedule_container"], div[class*="scheduled-container"]').outerHTML.slice(0, 1000) : null
    };
  });
  console.log('Pickers:', JSON.stringify(pickers, null, 2));
}

test().catch(console.error);
