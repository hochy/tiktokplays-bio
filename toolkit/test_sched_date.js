const puppeteer = require('puppeteer-core');

async function test() {
  const browser = await puppeteer.connect({ browserURL: 'http://127.0.0.1:9222', defaultViewport: null });
  const pages = await browser.pages();
  const ttPage = pages.find(p => p.url().includes('tiktok.com'));

  // 1. Open date picker
  console.log('Opening date picker...');
  await ttPage.evaluate(() => {
    const dateTrigger = document.querySelector('[aria-label="Select date"]');
    if (dateTrigger) dateTrigger.click();
  });
  await new Promise(r => setTimeout(r, 800));

  // Inspect calendar days
  const calInfo = await ttPage.evaluate(() => {
    const days = Array.from(document.querySelectorAll('.DatePicker__day, .calendar-wrapper .day, [role="gridcell"]')).map(d => ({
      text: d.innerText.trim(),
      className: d.className,
      ariaSelected: d.getAttribute('aria-selected'),
      disabled: d.disabled || d.className.includes('disabled')
    }));
    return {
      totalDays: days.length,
      sampleDays: days.slice(10, 25)
    };
  });
  console.log('Calendar info:', JSON.stringify(calInfo, null, 2));

  // Try selecting day 17
  const selectDayRes = await ttPage.evaluate((tDay) => {
    const days = Array.from(document.querySelectorAll('.DatePicker__day, .calendar-wrapper .day, [role="gridcell"]'));
    const d = days.find(el => el.innerText.trim() === String(tDay) && !el.className.includes('disabled') && !el.disabled);
    if (d) {
      d.click();
      return { success: true, text: d.innerText.trim() };
    }
    return { success: false };
  }, 17);
  console.log('Select day 17:', selectDayRes);
  await new Promise(r => setTimeout(r, 800));

  // Verify container text
  const text = await ttPage.evaluate(() => document.querySelector('[data-e2e="schedule_container"]').innerText);
  console.log('Container text after date set:', text);

  process.exit(0);
}

test().catch(err => {
  console.error(err);
  process.exit(1);
});
