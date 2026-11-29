const puppeteer = require("puppeteer-core");
const fs = require("fs");
const path = require("path");

async function main() {
  const portPath = path.join(process.env.HOME, ".config/google-chrome/DevToolsActivePort");
  const [port, rawPath] = fs.readFileSync(portPath, "utf8").trim().split("\n");
  const browser = await puppeteer.connect({ browserWSEndpoint: `ws://127.0.0.1:${port}${rawPath}`, defaultViewport: null });

  try {
    const pages = await browser.pages();
    const page = pages.find(p => p.url().includes("tiktokstudio/content"));
    if (!page) {
      console.log("TikTok Studio page not found");
      return;
    }

    console.log("Clicking '...' on Row 2 at (1820, 348)...");
    await page.mouse.click(1820, 348);
    await new Promise(r => setTimeout(r, 800));

    // Look for Delete menu item
    const clickedDelete = await page.evaluate(() => {
      const items = Array.from(document.querySelectorAll("div, span, button, li"));
      const del = items.find(el => el.innerText && el.innerText.trim() === "Delete");
      if (del) {
        del.click();
        return true;
      }
      return false;
    });
    console.log("Clicked Delete item:", clickedDelete);

    if (clickedDelete) {
      await new Promise(r => setTimeout(r, 1000));
      const confirmed = await page.evaluate(() => {
        const btns = Array.from(document.querySelectorAll("button"));
        const btn = btns.find(b => b.innerText && b.innerText.trim() === "Delete");
        if (btn) {
          btn.click();
          return true;
        }
        return false;
      });
      console.log("Confirmed delete modal:", confirmed);
      await new Promise(r => setTimeout(r, 3000));
    }

    // Refresh and screenshot
    await page.reload({ waitUntil: "domcontentloaded" });
    await new Promise(r => setTimeout(r, 4000));
    await page.screenshot({ path: "/home/jeremy/.gemini/antigravity/brain/168244b0-fe53-4ca8-8a8d-7adba60ad03d/fourlights_clean_scheduled.png" });
    console.log("Screenshot updated!");
  } finally {
    await browser.disconnect();
  }
}

main().catch(console.error);
