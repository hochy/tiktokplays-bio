const puppeteer = require('puppeteer-core');

async function test() {
  const browser = await puppeteer.connect({ browserURL: 'http://127.0.0.1:9222', defaultViewport: null });
  const pages = await browser.pages();
  const ttPage = pages.find(p => p.url().includes('tiktok.com'));

  // 1. Open time picker
  console.log('Opening time picker...');
  await ttPage.evaluate(() => {
    const timeTrigger = document.querySelector('[aria-label="Select time"]');
    if (timeTrigger) timeTrigger.click();
  });
  await new Promise(r => setTimeout(r, 800));

  // Select Hour 16 & Minute 30
  const timeSetResult = await ttPage.evaluate(() => {
    const hCol = document.querySelector('.TimePicker__column[aria-label="Hours"], div[aria-label="Hours"]');
    const mCol = document.querySelector('.TimePicker__column[aria-label="Minutes"], div[aria-label="Minutes"]');
    if (!hCol || !mCol) return { success: false, reason: 'Columns not found' };
    
    const hBtn = Array.from(hCol.querySelectorAll('button, div')).find(b => b.innerText.trim() === '16');
    if (hBtn) hBtn.click();
    
    const mBtn = Array.from(mCol.querySelectorAll('button, div')).find(b => b.innerText.trim() === '30');
    if (mBtn) mBtn.click();
    
    return { success: true, hFound: !!hBtn, mFound: !!mBtn };
  });
  console.log('Time set result:', timeSetResult);
  await new Promise(r => setTimeout(r, 400));

  // Close time picker
  await ttPage.keyboard.press('Escape');
  await new Promise(r => setTimeout(r, 500));

  // Verify container text
  const text = await ttPage.evaluate(() => document.querySelector('[data-e2e="schedule_container"]').innerText);
  console.log('Container text:', text);

  // Check Schedule button
  const schedBtn = await ttPage.evaluate(() => {
    const btns = Array.from(document.querySelectorAll('button'));
    const b = btns.find(btn => btn.innerText.trim() === 'Schedule');
    return b ? { found: true, disabled: b.disabled } : { found: false };
  });
  console.log('Schedule button:', schedBtn);

  process.exit(0);
}

test().catch(err => {
  console.error(err);
  process.exit(1);
});
