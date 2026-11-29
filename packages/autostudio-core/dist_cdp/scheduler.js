#!/usr/bin/env node
/**
 * AutoStudio Core CDP Distribution Driver
 * Connects to user's local Chrome via CDP (port 9222), enforces account isolation,
 * and schedules media using the centralized selectors.json registry.
 */

const fs = require("fs");
const path = require("path");

function parseArgs(argv) {
  const args = {};
  for (let i = 2; i < argv.length; i++) {
    const key = argv[i];
    if (!key.startsWith("--")) continue;
    const name = key.slice(2);
    const next = argv[i + 1];
    if (!next || next.startsWith("--")) {
      args[name] = true;
    } else {
      args[name] = next;
      i++;
    }
  }
  return args;
}

function loadSelectors(selectorsPath) {
  const fallback = path.resolve(__dirname, "../src/autostudio_core/selectors.json");
  const target = selectorsPath && fs.existsSync(selectorsPath) ? selectorsPath : fallback;
  return JSON.parse(fs.readFileSync(target, "utf-8"));
}

async function verifyTikTokAccount(page, endpoint, expectedAccount) {
  const active = await page.evaluate(async (ep) => {
    try {
      const res = await fetch(ep);
      const data = await res.json();
      return data?.data?.username || null;
    } catch {
      return null;
    }
  }, endpoint);

  if (active !== expectedAccount) {
    throw new Error(
      `ACCOUNT ISOLATION ABORT: Active user is "${active}", expected "${expectedAccount}".`
    );
  }
  return active;
}

async function scheduleTikTok(args, selectors) {
  const tt = selectors.tiktok;
  const puppeteer = require("puppeteer-core");
  const browserURL = args["cdp-url"] || "http://127.0.0.1:9222";

  const browser = await puppeteer.connect({ browserURL, defaultViewport: null });
  try {
    const pages = await browser.pages();
    let page = pages.find((p) => p.url().includes("tiktok.com")) || (await browser.newPage());

    if (!page.url().includes("/tiktokstudio/upload")) {
      await page.goto(tt.uploadUrl, { waitUntil: "domcontentloaded", timeout: 30000 });
      await new Promise((r) => setTimeout(r, 3000));
    }

    if (args["expected-account"]) {
      await verifyTikTokAccount(page, tt.accountInfoEndpoint, args["expected-account"]);
    }

    await page.bringToFront();
    await page.waitForSelector(tt.fileInput, { timeout: 20000 });
    const fileInput = await page.$(tt.fileInput);
    await fileInput.uploadFile(args.file);
    await new Promise((r) => setTimeout(r, 5000));

    await page.waitForSelector(tt.captionEditor, { timeout: 45000 });
    await page.click(tt.captionEditor);
    await page.keyboard.down("Control");
    await page.keyboard.press("KeyA");
    await page.keyboard.up("Control");
    await page.keyboard.press("Backspace");
    if (args.caption) {
      await page.keyboard.type(args.caption, { delay: 15 });
    }
    await page.keyboard.press("Escape");

    await page.evaluate((radioSel) => {
      const el = document.querySelector(radioSel);
      if (el) {
        el.scrollIntoView({ block: "center" });
        el.click();
      }
    }, tt.scheduleRadio);

    console.log(
      JSON.stringify({
        status: "ready",
        platform: "tiktok",
        account: args["expected-account"] || null,
        file: args.file,
      })
    );
  } finally {
    await browser.disconnect();
  }
}

async function main() {
  const args = parseArgs(process.argv);
  if (!args.file) {
    console.error("Missing required --file argument");
    process.exit(2);
  }
  if (!fs.existsSync(args.file)) {
    console.error(`File not found: ${args.file}`);
    process.exit(2);
  }

  const selectors = loadSelectors(args.selectors);
  const platform = args.platform || "tiktok";

  if (args["dry-run"]) {
    console.log(
      JSON.stringify({
        status: "dry-run",
        platform,
        cdpUrl: args["cdp-url"] || "http://127.0.0.1:9222",
        expectedAccount: args["expected-account"] || null,
        file: path.resolve(args.file),
        selectorsVersion: selectors.version,
      })
    );
    return;
  }

  if (platform === "tiktok") {
    await scheduleTikTok(args, selectors);
  } else {
    throw new Error(`Platform "${platform}" scheduling not yet enabled in unified driver`);
  }
}

main().catch((err) => {
  console.error(err.message || err);
  process.exit(1);
});
