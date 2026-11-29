const puppeteer = require("puppeteer-core");
const fs = require("fs");
const path = require("path");

async function getBrowser() {
  const portPath = path.join(process.env.HOME, ".config/google-chrome/DevToolsActivePort");
  const [port, rawPath] = fs.readFileSync(portPath, "utf8").trim().split("\n");
  const wsUrl = `ws://127.0.0.1:${port}${rawPath}`;
  return await puppeteer.connect({ browserWSEndpoint: wsUrl, defaultViewport: null });
}

async function getYTPage(browser) {
  const pages = await browser.pages();
  let ytPage = pages.find(p => p.url().includes("studio.youtube.com"));
  if (!ytPage) {
    ytPage = await browser.newPage();
    await ytPage.goto("https://studio.youtube.com/channel/UCv4BlsOm9sXI2W4CzvXqoOw/videos/upload", { waitUntil: "domcontentloaded" });
  }
  return ytPage;
}

async function listVideos() {
  const browser = await getBrowser();
  try {
    const ytPage = await getYTPage(browser);
    await ytPage.bringToFront();
    if (!ytPage.url().includes("/videos/upload")) {
      await ytPage.goto("https://studio.youtube.com/channel/UCv4BlsOm9sXI2W4CzvXqoOw/videos/upload", { waitUntil: "domcontentloaded" });
    }
    await new Promise(r => setTimeout(r, 4000));
    await ytPage.screenshot({ path: "/tmp/yt_studio_uploads.png" });

    const videos = await ytPage.evaluate(() => {
      const rows = document.querySelectorAll("ytcp-video-row");
      const list = [];
      rows.forEach(r => {
        const titleEl = r.querySelector("#video-title");
        const visEl = r.querySelector(".cell-body.tablecell-visibility");
        const dateEl = r.querySelector(".cell-body.tablecell-date");
        const linkEl = r.querySelector("a#video-title");
        list.push({
          title: titleEl ? titleEl.innerText.trim() : "",
          visibility: visEl ? visEl.innerText.trim() : "",
          date: dateEl ? dateEl.innerText.trim() : "",
          href: linkEl ? linkEl.href : ""
        });
      });
      return list;
    });

    console.log("Videos in Uploads tab:");
    console.log(JSON.stringify(videos, null, 2));
    return videos;
  } finally {
    await browser.disconnect();
  }
}

if (require.main === module) {
  listVideos().catch(err => {
    console.error("Error in listVideos:", err);
    process.exit(1);
  });
}

module.exports = { getBrowser, getYTPage, listVideos };
