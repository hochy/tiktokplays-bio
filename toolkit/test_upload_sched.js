const puppeteer = require('puppeteer-core');
const path = require('path');

async function sleep(ms) {
  return new Promise(r => setTimeout(r, ms));
}

async function run() {
  const browser = await puppeteer.connect({ browserURL: 'http://127.0.0.1:9222', defaultViewport: null });
  const pages = await browser.pages();
  const page = pages.find(p => p.url().includes('tiktok.com'));
  if (!page) throw new Error("No TikTok page found");

  console.log("Navigating to upload page...");
  await page.goto('https://www.tiktok.com/tiktokstudio/upload?from=upload', { waitUntil: 'domcontentloaded' });
  await sleep(3000);

  // Check dropzone
  await page.waitForSelector('input[type="file"]', { timeout: 15000 });
  const fileInput = await page.$('input[type="file"]');
  const videoPath = '/home/jeremy/PhoneShare/tea_01_pedro_pascal.mp4';
  console.log("Uploading file:", videoPath);
  await fileInput.uploadFile(videoPath);

  console.log("Waiting for video upload to finish...");
  for (let i = 0; i < 40; i++) {
    await sleep(1500);
    const state = await page.evaluate(() => {
      const text = document.body.innerText;
      const uploaded = text.includes('Uploaded') || text.includes('100%');
      const hasEditor = !!document.querySelector('.public-DraftEditor-content');
      return { uploaded, hasEditor };
    });
    if (state.uploaded && state.hasEditor) {
      console.log("Video uploaded and form ready!");
      break;
    }
  }

  // Set caption
  const caption = "How did Pedro Pascal manage to book literally every single major blockbuster in Hollywood at age 49? From Reed Richards in Marvel's Fantastic Four to Gladiator II and The Last of Us, he is officially the most in-demand actor in the world ☕️🎬 What's your favorite Pedro Pascal role so far? Drop it below! 👇 #EntertainmentTea #PedroPascal #Gladiator2 #TheLastOfUs #FantasticFour #CelebrityNews #PopCulture";
  console.log("Setting caption...");
  await page.evaluate((cap) => {
    const editor = document.querySelector('.public-DraftEditor-content');
    if (!editor) return false;
    editor.focus();
    document.execCommand('selectAll', false, null);
    document.execCommand('delete', false, null);
    document.execCommand('insertText', false, cap);
    editor.dispatchEvent(new Event('input', { bubbles: true }));
    return true;
  }, caption);
  await sleep(1500);

  // Inspect schedule radio and options
  const schedStatus = await page.evaluate(() => {
    const labels = Array.from(document.querySelectorAll('label.Radio__root, label'));
    const schedLabel = labels.find(l => l.innerText.includes('Schedule'));
    if (schedLabel) {
      schedLabel.scrollIntoView({ block: 'center' });
      schedLabel.click();
      return "Clicked Schedule radio";
    }
    return "Schedule radio not found";
  });
  console.log("Schedule radio status:", schedStatus);
  await sleep(2000);

  // Check date & time pickers
  const pickers = await page.evaluate(() => {
    const dateInput = document.querySelector('[aria-label="Select date"], input[placeholder*="date" i]');
    const timeInput = document.querySelector('[aria-label="Select time"], input[placeholder*="time" i]');
    return {
      hasDate: !!dateInput,
      dateAria: dateInput ? dateInput.getAttribute('aria-label') : null,
      hasTime: !!timeInput,
      timeAria: timeInput ? timeInput.getAttribute('aria-label') : null
    };
  });
  console.log("Pickers:", pickers);

  await browser.disconnect();
}

run().catch(console.error);
