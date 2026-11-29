const puppeteer = require('puppeteer-core');
(async () => {
  const browser = await puppeteer.connect({ browserURL: 'http://127.0.0.1:9222', defaultViewport: { width: 1440, height: 900 } });
  const pages = await browser.pages();
  const page = pages.find(p => p.url().includes('tiktok.com'));
  const input = await page.$('input[placeholder*="Search"]');
  if (input) {
    await input.click({ clickCount: 3 });
    await input.type('#EntertainmentTea');
    await page.keyboard.press('Enter');
    await new Promise(r => setTimeout(r, 3000));
  }
  await page.screenshot({ path: '/home/jeremy/.gemini/antigravity/brain/0897bcba-1d1b-43be-88af-52ee1c15228d/batch2_search_confirmation.png' });
  await browser.disconnect();
})();
