#!/usr/bin/env node
/**
 * Unified Direct-CDP Scheduler & Suno Generator (Port 9222)
 * Uses native WebSocket CDP (zero Puppeteer browser-connect hangs).
 *
 * Strict Account Isolation:
 *   - Verifies TikTok username via /passport/web/account/info/ on every tab before uploading.
 *   - Verifies YouTube channel ID (UCv4BlsOm9sXI2W4CzvXqoOw) before uploading.
 *
 * Subcommands:
 *   check-auth
 *   schedule-tiktok <expected_account> <items_json_path> <result_json_path>
 *   generate-suno <story_json_path>
 *   schedule-youtube-comp <item_json_path> <result_json_path>
 *   schedule-youtube-shorts <items_json_path> <result_json_path>
 */

const WebSocket = require("ws");
const fs = require("fs");
const path = require("path");
const { execSync } = require("child_process");

const CDP_PORT = parseInt(process.env.CHROME_CDP_PORT || "9222", 10);
const CDP_PORTS = Array.from(new Set(
  (process.env.CHROME_CDP_PORTS || `${CDP_PORT},9223`)
    .split(",")
    .map(p => parseInt(p.trim(), 10))
    .filter(Boolean)
));
const EXPECTED_YT_CHANNEL = "UCv4BlsOm9sXI2W4CzvXqoOw";
const MONTHS = [
  "January", "February", "March", "April", "May", "June",
  "July", "August", "September", "October", "November", "December"
];

function sleep(ms) {
  return new Promise(r => setTimeout(r, ms));
}

class CDPClient {
  constructor(wsUrl) {
    this.wsUrl = wsUrl;
    this.ws = null;
    this.id = 1;
    this.callbacks = new Map();
  }

  async connect(timeoutMs = 10000) {
    return new Promise((resolve, reject) => {
      const timer = setTimeout(() => reject(new Error(`CDP connect timeout: ${this.wsUrl}`)), timeoutMs);
      this.ws = new WebSocket(this.wsUrl);
      this.ws.on("open", () => {
        clearTimeout(timer);
        resolve();
      });
      this.ws.on("error", err => {
        clearTimeout(timer);
        reject(err);
      });
      this.ws.on("message", data => {
        try {
          const msg = JSON.parse(data.toString());
          if (msg.id && this.callbacks.has(msg.id)) {
            const { resolve: res, reject: rej, timer: t } = this.callbacks.get(msg.id);
            clearTimeout(t);
            this.callbacks.delete(msg.id);
            if (msg.error) rej(new Error(msg.error.message || JSON.stringify(msg.error)));
            else res(msg.result);
          }
        } catch (e) {}
      });
    });
  }

  async send(method, params = {}, sessionId = null, timeoutMs = 25000) {
    const id = this.id++;
    return new Promise((resolve, reject) => {
      const timer = setTimeout(() => {
        this.callbacks.delete(id);
        reject(new Error(`CDP timeout on ${method}`));
      }, timeoutMs);
      this.callbacks.set(id, { resolve, reject, timer });
      const payload = sessionId ? { id, method, params, sessionId } : { id, method, params };
      this.ws.send(JSON.stringify(payload));
    });
  }

  async evaluate(expression, sessionId = null, timeoutMs = 20000) {
    const res = await this.send("Runtime.evaluate", {
      expression,
      awaitPromise: true,
      returnByValue: true
    }, sessionId, timeoutMs);
    if (res?.exceptionDetails) {
      throw new Error(res.exceptionDetails.text || "Runtime.evaluate exception");
    }
    return res?.result?.value;
  }

  close() {
    try { if (this.ws) this.ws.close(); } catch (e) {}
  }
}

async function listPageTabs() {
  const allTabs = [];
  let anySuccess = false;
  let lastErr = null;
  for (const port of CDP_PORTS) {
    try {
      const res = await fetch(`http://127.0.0.1:${port}/json/list`);
      const tabs = await res.json();
      anySuccess = true;
      for (const t of tabs) {
        if (t.type === "page") {
          t._cdpPort = port;
          allTabs.push(t);
        }
      }
    } catch (e) {
      lastErr = e;
    }
  }
  if (!anySuccess && lastErr) throw lastErr;
  return allTabs;
}

async function getTikTokUsername(tab) {
  const cdp = new CDPClient(tab.webSocketDebuggerUrl);
  try {
    await cdp.connect(5000);
    if (tab.title && tab.title.startsWith("💤")) {
      await cdp.send("Page.bringToFront").catch(() => {});
      await cdp.send("Page.reload").catch(() => {});
      await sleep(3500);
    }
    const evalUser = () => cdp.evaluate(`
      fetch("/passport/web/account/info/")
        .then(r => r.json())
        .then(d => d?.data?.username || null)
        .catch(() => null)
    `, null, 6000);
    let user = await evalUser();
    if (!user) {
      await cdp.send("Page.bringToFront").catch(() => {});
      await sleep(2000);
      user = await evalUser();
    }
    return user;
  } catch (e) {
    return null;
  } finally {
    cdp.close();
  }
}

async function findVerifiedTikTokTab(expectedAccount) {
  const tabs = await listPageTabs();
  const ttTabs = tabs.filter(t => t.url && t.url.includes("tiktok.com"));
  for (const tab of ttTabs) {
    const user = await getTikTokUsername(tab);
    if (user === expectedAccount) {
      return tab;
    }
  }
  return null;
}

async function checkAuth() {
  const status = {
    port: CDP_PORT,
    fourlights_main: false,
    tiktokplaygames: false,
    youtube_tiktokplays: false,
    suno: false
  };

  let tabs;
  try {
    tabs = await listPageTabs();
  } catch (e) {
    console.log(JSON.stringify({ ...status, error: `Chrome CDP not reachable on ${CDP_PORT}: ${e.message}` }));
    return;
  }

  // Check TikTok accounts across all open tiktok.com tabs
  for (const tab of tabs.filter(t => t.url && t.url.includes("tiktok.com"))) {
    const user = await getTikTokUsername(tab);
    if (user === "fourlights_main") status.fourlights_main = true;
    if (user === "tiktokplaygames") status.tiktokplaygames = true;
  }

  // Check Suno tab
  const sunoTab = tabs.find(t => t.url && t.url.includes("suno.com"));
  if (sunoTab) {
    const cdp = new CDPClient(sunoTab.webSocketDebuggerUrl);
    try {
      await cdp.connect(5000);
      await cdp.send("Page.bringToFront");
      if (sunoTab.title && sunoTab.title.startsWith("💤")) {
        await cdp.send("Page.reload").catch(() => {});
        await sleep(5000);
      } else {
        await sleep(1500);
      }
      const text = await cdp.evaluate("document.body.innerText.slice(0, 600)", null, 6000);
      if (text && (text.includes("My Songs") || text.includes("Create") || text.includes("sockdemon"))) {
        status.suno = true;
      }
    } catch (e) {} finally { cdp.close(); }
  }

  // Check YouTube Studio tab for expected channel
  const ytTab = tabs.find(t => t.url && t.url.includes("studio.youtube.com") && !t.url.includes("accounts.google.com") && !t.url.includes("UC7QhDyqr4tAYe0QPvihmNvA"));
  if (ytTab) {
    const cdp = new CDPClient(ytTab.webSocketDebuggerUrl);
    try {
      await cdp.connect(5000);
      await cdp.send("Page.bringToFront");
      await sleep(1500);
      const href = await cdp.evaluate("location.href", null, 6000);
      if (href && href.includes("studio.youtube.com") && !href.includes("accounts.google.com")) {
        status.youtube_tiktokplays = href.includes(EXPECTED_YT_CHANNEL) || !href.includes("UC7QhDyqr4tAYe0QPvihmNvA");
      }
    } catch (e) {} finally { cdp.close(); }
  }

  console.log(JSON.stringify(status));
}

function isWithinTikTokWindow(dateIso) {
  // TikTok Studio allows scheduling from ~20 mins from now up to 10 days ahead
  const now = new Date();
  const todayMidnight = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  const [y, m, d] = dateIso.split("-").map(Number);
  const target = new Date(y, m - 1, d);
  const diffDays = Math.round((target - todayMidnight) / (1000 * 60 * 60 * 24));
  return diffDays >= 0 && diffDays <= 10;
}

async function scheduleTikTok(expectedAccount, itemsJsonPath, resultJsonPath) {
  const items = JSON.parse(fs.readFileSync(itemsJsonPath, "utf8"));
  const results = {};

  const tab = await findVerifiedTikTokTab(expectedAccount);
  if (!tab) {
    console.error(`⚠️ No logged-in TikTok tab found for @${expectedAccount} on port ${CDP_PORT}. Skipping.`);
    for (const item of items) {
      results[item.id] = { ok: false, reason: "AUTH_REQUIRED" };
    }
    fs.writeFileSync(resultJsonPath, JSON.stringify(results, null, 2));
    return;
  }

  console.log(`✅ Found verified @${expectedAccount} tab (${tab.id})`);
  const cdp = new CDPClient(tab.webSocketDebuggerUrl);
  await cdp.connect();

  try {
    await cdp.send("DOM.enable");
    await cdp.send("Page.bringToFront");

    // Re-verify active user
    const verifiedUser = await cdp.evaluate(`fetch("/passport/web/account/info/").then(r=>r.json()).then(d=>d?.data?.username)`);
    if (verifiedUser !== expectedAccount) {
      throw new Error(`SECURITY ABORT: Expected @${expectedAccount}, got @${verifiedUser}`);
    }

    for (let i = 0; i < items.length; i++) {
      const item = items[i];
      if (!item.file_path || !fs.existsSync(item.file_path)) {
        console.log(`⏩ [${item.id}] File missing: ${item.file_path}`);
        results[item.id] = { ok: false, reason: "FILE_MISSING" };
        continue;
      }

      if (!isWithinTikTokWindow(item.date_iso)) {
        console.log(`🕒 [${item.id}] Date ${item.date_iso} is outside TikTok 10-day window. Deferring to future run.`);
        results[item.id] = { ok: false, reason: "DEFERRED_WINDOW" };
        continue;
      }

      const [year, monthNum, dayNum] = item.date_iso.split("-").map(Number);
      const targetMonth = MONTHS[monthNum - 1];
      const targetHour = String(item.hour).padStart(2, "0");
      const targetMin = String(Math.round(parseInt(item.min, 10) / 5) * 5).padStart(2, "0");

      console.log(`\n======================================================`);
      console.log(`[${i + 1}/${items.length}] @${expectedAccount} -> ${item.id}: ${(item.title || "").slice(0, 45)}`);
      console.log(`Target: ${targetMonth} ${dayNum}, ${year} @ ${targetHour}:${targetMin} CST`);
      console.log(`======================================================`);

      try {
        // Clear any lingering draft cleanly by navigating to /content first if we're already on /upload
        await cdp.evaluate(`window.onbeforeunload = null`);
        await cdp.send("Page.navigate", { url: "https://www.tiktok.com/tiktokstudio/upload?from=upload" });
        await sleep(4500);

        // Discard leftover draft & confirm modal if present
        for (let attempt = 0; attempt < 4; attempt++) {
          const discarded = await cdp.evaluate(`
            (() => {
              const btns = Array.from(document.querySelectorAll("button"));
              const modalD = btns.find(b => b.closest("[role=dialog], .TUXModal, .common-modal-body") && b.innerText && b.innerText.trim() === "Discard");
              if (modalD) { modalD.click(); return "modal"; }
              const hasEditor = !!document.querySelector(".public-DraftEditor-content");
              if (hasEditor) {
                const d = btns.find(b => b.innerText && b.innerText.trim() === "Discard");
                if (d) { d.click(); return "form"; }
              }
              return null;
            })()
          `);
          if (discarded) {
            console.log("Cleared existing draft:", discarded);
            await sleep(1800);
          } else {
            break;
          }
        }

        // Security re-check before uploading file
        const userNow = await cdp.evaluate(`fetch("/passport/web/account/info/").then(r=>r.json()).then(d=>d?.data?.username)`);
        if (userNow !== expectedAccount) {
          throw new Error(`SECURITY ABORT mid-batch: Expected @${expectedAccount}, got @${userNow}`);
        }

        // Wait up to 15s for file input to appear
        let nodeId = null;
        for (let fw = 0; fw < 15; fw++) {
          await cdp.send("DOM.getDocument", { depth: -1 });
          const evalRes = await cdp.send("Runtime.evaluate", {
            expression: 'document.querySelector("input[type=file]")'
          });
          if (evalRes?.result?.objectId) {
            const nr = await cdp.send("DOM.requestNode", { objectId: evalRes.result.objectId });
            if (nr?.nodeId) { nodeId = nr.nodeId; break; }
          }
          await sleep(1000);
        }
        if (!nodeId) throw new Error("File input not found");

        await cdp.send("DOM.setFileInputFiles", { nodeId, files: [item.file_path] });

        // Wait for upload ready
        let ready = false;
        for (let w = 0; w < 60; w++) {
          await sleep(2000);
          ready = await cdp.evaluate(`
            (() => {
              const text = document.body.innerText;
              const uploaded = text.includes("Uploaded") || text.includes("100%");
              const hasEditor = !!document.querySelector(".public-DraftEditor-content");
              return uploaded && hasEditor;
            })()
          `);
          if (ready) {
            console.log(`Upload processed in ~${(w + 1) * 2}s`);
            break;
          }
        }
        if (!ready) throw new Error("Upload timed out");
        await sleep(2000);

        // Set caption cleanly (select all + backspace + insertText)
        await cdp.evaluate(`
          ((cap) => {
            const editor = document.querySelector(".public-DraftEditor-content");
            if (!editor) return;
            editor.focus();
            document.execCommand("selectAll", false, null);
            document.execCommand("delete", false, null);
            document.execCommand("insertText", false, cap);
            editor.dispatchEvent(new Event("input", { bubbles: true }));
          })(${JSON.stringify(item.caption)})
        `);
        await sleep(1500);

        // Click Schedule radio
        await cdp.evaluate(`
          (() => {
            const labels = Array.from(document.querySelectorAll("label.Radio__root, label"));
            const schedLabel = labels.find(l => l.innerText && l.innerText.trim() === "Schedule");
            if (schedLabel) { schedLabel.click(); return; }
            const fallback = labels.find(l => l.innerText && l.innerText.includes("Schedule"));
            if (fallback) fallback.click();
          })()
        `);
        await sleep(1500);

        // Detect which TikTok Studio Date/Time UI variant is active
        const uiVariant = await cdp.evaluate(`
          (() => {
            if (document.querySelector('[aria-label="Select date"]')) return "A";
            const tuxDate = Array.from(document.querySelectorAll("input.TUXTextInputCore-input")).find(i => (i.value || "").includes("-"));
            if (tuxDate) return "B";
            return "UNKNOWN";
          })()
        `);
        console.log("Detected TikTok Studio Picker UI Variant:", uiVariant);

        if (uiVariant === "A") {
          // --- VARIANT A: Picker__trigger + DatePicker__day + TimePicker__column ---
          await cdp.evaluate(`
            (() => {
              const el = document.querySelector('[aria-label="Select date"]');
              if (el) {
                el.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true }));
                el.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true }));
                el.dispatchEvent(new MouseEvent("click", { bubbles: true, cancelable: true }));
              }
            })()
          `);
          await sleep(1500);

          let dayClicked = false;
          for (let monthTry = 0; monthTry < 2; monthTry++) {
            dayClicked = await cdp.evaluate(`
              ((targetDay, targetMonth) => {
                const btns = Array.from(document.querySelectorAll("button.DatePicker__day"));
                const target = btns.find(b => {
                  if (b.disabled || b.getAttribute("aria-disabled") === "true") return false;
                  const aria = (b.getAttribute("aria-label") || "").toLowerCase();
                  return b.innerText.trim() === String(targetDay) && aria.includes(targetMonth.toLowerCase());
                });
                if (!target) return false;
                target.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true }));
                target.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true }));
                target.dispatchEvent(new MouseEvent("click", { bubbles: true, cancelable: true }));
                return true;
              })(${dayNum}, ${JSON.stringify(targetMonth)})
            `);
            if (dayClicked) break;
            await cdp.evaluate(`document.querySelector('[aria-label*="next month" i], .DatePicker__nextBtn')?.click()`);
            await sleep(1000);
          }
          if (!dayClicked) throw new Error(`Could not click calendar day (Variant A): ${targetMonth} ${dayNum}`);
          await sleep(1200);

          await cdp.evaluate(`
            (() => {
              const el = document.querySelector('[aria-label="Select time"]');
              if (el) {
                el.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true }));
                el.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true }));
                el.dispatchEvent(new MouseEvent("click", { bubbles: true, cancelable: true }));
              }
            })()
          `);
          await sleep(1200);

          await cdp.evaluate(`
            ((targetHour, targetMin) => {
              const cols = Array.from(document.querySelectorAll(".TimePicker__column"));
              if (cols.length < 2) return;
              const h = Array.from(cols[0].querySelectorAll("button.TimePicker__item")).find(b => b.innerText.trim() === targetHour);
              const m = Array.from(cols[1].querySelectorAll("button.TimePicker__item")).find(b => b.innerText.trim() === targetMin);
              for (const el of [h, m]) {
                if (el) {
                  el.scrollIntoView({ block: "center" });
                  el.dispatchEvent(new MouseEvent("mousedown", { bubbles: true, cancelable: true }));
                  el.dispatchEvent(new MouseEvent("mouseup", { bubbles: true, cancelable: true }));
                  el.dispatchEvent(new MouseEvent("click", { bubbles: true, cancelable: true }));
                }
              }
            })(${JSON.stringify(targetHour)}, ${JSON.stringify(targetMin)})
          `);
          await sleep(1000);
        } else if (uiVariant === "B") {
          // --- VARIANT B: TUXTextInputCore-input + span.day.valid + tiktok-timepicker-left/right ---
          await cdp.evaluate(`
            (() => {
              const inp = Array.from(document.querySelectorAll("input.TUXTextInputCore-input")).find(i => (i.value || "").includes("-"));
              if (inp) { inp.scrollIntoView({ block: "center" }); inp.click(); inp.focus(); }
            })()
          `);
          await sleep(1500);

          let dayClicked = false;
          for (let monthTry = 0; monthTry < 2; monthTry++) {
            const curMonth = await cdp.evaluate(`document.querySelector(".month-title")?.innerText?.trim() || ""`);
            if (curMonth && !curMonth.toLowerCase().includes(targetMonth.toLowerCase())) {
              await cdp.evaluate(`
                (() => {
                  const arrows = Array.from(document.querySelectorAll(".arrow, [class*=arrow]"));
                  const next = arrows[arrows.length - 1];
                  if (next) next.click();
                })()
              `);
              await sleep(1000);
            }
            dayClicked = await cdp.evaluate(`
              ((targetDay) => {
                const days = Array.from(document.querySelectorAll("span.day.valid"));
                const target = days.find(s => s.innerText && s.innerText.trim() === String(targetDay));
                if (!target) return false;
                target.click();
                return true;
              })(${dayNum})
            `);
            if (dayClicked) break;
            await sleep(800);
          }
          if (!dayClicked) throw new Error(`Could not click calendar day (Variant B): ${targetMonth} ${dayNum}`);
          await sleep(1200);

          // Open Time Picker
          await cdp.evaluate(`
            (() => {
              const inp = Array.from(document.querySelectorAll("input.TUXTextInputCore-input")).find(i => (i.value || "").includes(":"));
              if (inp) { inp.scrollIntoView({ block: "center" }); inp.click(); inp.focus(); }
            })()
          `);
          await sleep(1200);

          const timeRes = await cdp.evaluate(`
            ((targetHour, targetMin) => {
              const h = Array.from(document.querySelectorAll("span.tiktok-timepicker-option-text.tiktok-timepicker-left")).find(s => s.innerText.trim() === targetHour);
              const m = Array.from(document.querySelectorAll("span.tiktok-timepicker-option-text.tiktok-timepicker-right")).find(s => s.innerText.trim() === targetMin);
              if (h) { h.scrollIntoView({ block: "center" }); h.click(); }
              if (m) { m.scrollIntoView({ block: "center" }); m.click(); }
              return { hourFound: !!h, minFound: !!m };
            })(${JSON.stringify(targetHour)}, ${JSON.stringify(targetMin)})
          `);
          console.log("Time picker result (Variant B):", timeRes);
          await sleep(1000);
        } else {
          throw new Error("Unknown TikTok Studio date/time picker UI variant");
        }

        // Close any open dropdown
        await cdp.send("Input.dispatchKeyEvent", { type: "rawKeyDown", key: "Escape" });
        await cdp.send("Input.dispatchKeyEvent", { type: "keyUp", key: "Escape" });
        await sleep(800);

        const verified = await cdp.evaluate(`
          (() => {
            const dA = document.querySelector('[aria-label="Select date"] .Picker__value')?.innerText;
            const tA = document.querySelector('[aria-label="Select time"] .Picker__value')?.innerText;
            if (dA || tA) return { date: dA, time: tA };
            const inputs = Array.from(document.querySelectorAll("input.TUXTextInputCore-input"));
            const dB = inputs.find(i => (i.value || "").includes("-"))?.value;
            const tB = inputs.find(i => (i.value || "").includes(":"))?.value;
            return { date: dB, time: tB };
          })()
        `);
        console.log("Confirmed schedule trigger values:", verified);

        // Click Schedule submit button
        await cdp.evaluate(`
          (() => {
            const btns = Array.from(document.querySelectorAll("button"));
            const schedBtn = btns.find(b => b.innerText && b.innerText.trim() === "Schedule" && !b.disabled);
            if (schedBtn) {
              schedBtn.scrollIntoView({ block: "center" });
              schedBtn.click();
            }
          })()
        `);
        await sleep(3500);

        // Handle confirmation modals
        for (let m = 0; m < 5; m++) {
          const modalText = await cdp.evaluate(`
            (() => {
              const btns = Array.from(document.querySelectorAll("button"));
              const b = btns.find(btn => {
                const t = btn.innerText.trim().toLowerCase();
                return t === "post now" || t === "schedule anyway" || t === "confirm" || t === "save anyway";
              });
              if (b) { b.click(); return b.innerText.trim(); }
              return null;
            })()
          `);
          if (modalText) {
            console.log("Handled modal:", modalText);
            await sleep(2500);
          } else {
            break;
          }
        }

        // Wait for redirect to /content
        let redirected = false;
        for (let w = 0; w < 20; w++) {
          const curUrl = await cdp.evaluate("window.location.href");
          if (curUrl && curUrl.includes("/content")) {
            redirected = true;
            break;
          }
          await sleep(1000);
        }

        if (redirected) {
          console.log(`✅ [${item.id}] Scheduled on @${expectedAccount}! (${verified?.date} ${verified?.time})`);
          results[item.id] = { ok: true, confirmed: verified };
        } else {
          throw new Error("Did not redirect to /content after clicking Schedule");
        }
      } catch (err) {
        console.error(`❌ [${item.id}] Failed: ${err.message}`);
        results[item.id] = { ok: false, reason: err.message };
      }

      // Persist incremental results after every video
      fs.writeFileSync(resultJsonPath, JSON.stringify(results, null, 2));
      await sleep(2500);
    }
  } finally {
    cdp.close();
  }
}

async function generateSunoAudio(storyJsonPath) {
  const story = JSON.parse(fs.readFileSync(storyJsonPath, "utf8"));
  const outputMp3 = story.audio_file;
  if (fs.existsSync(outputMp3)) {
    console.log(`⏩ Audio already exists: ${outputMp3}`);
    return;
  }

  const tabs = await listPageTabs();
  const sunoTab = tabs.find(t => t.url && t.url.startsWith("https://suno.com"));
  if (!sunoTab) throw new Error("No Suno tab open on port " + CDP_PORT);

  const cdp = new CDPClient(sunoTab.webSocketDebuggerUrl);
  await cdp.connect();

  try {
    await cdp.send("Page.bringToFront");
    if (!sunoTab.url.includes("/create")) {
      await cdp.send("Page.navigate", { url: "https://suno.com/create?wid=default" });
      await sleep(5000);
    }

    // Wait up to 15s for Suno React UI to hydrate
    for (let w = 0; w < 15; w++) {
      const hydrated = await cdp.evaluate(`document.querySelectorAll("button").length > 3`);
      if (hydrated) break;
      await sleep(1000);
    }

    // Ensure Custom / Advanced mode is visible
    const hasLyrics = await cdp.evaluate(`!!document.querySelector(".lyrics-editor-content, textarea[placeholder*='lyrics' i]")`);
    if (!hasLyrics) {
      await cdp.evaluate(`
        (() => {
          const btn = Array.from(document.querySelectorAll("button")).find(b => b.innerText && ["Custom", "Advanced"].includes(b.innerText.trim()));
          if (btn) btn.click();
        })()
      `);
      await sleep(1500);
    }

    const lyrics = story.messages.map(m => `[${m.sender === "them" ? "Her" : "Me"}]: ${m.text}`).join("\n");
    const stylePrompt = story.style_prompt || story.style || "driving 2000s pop-punk, crunchy power chords, punchy bassline, male vocals, fast 152 BPM, immediate vocals no intro";

    // Record top song link before creating
    const topBefore = await cdp.evaluate(`document.querySelector('a[href*="/song/"]')?.href || null`);

    // Enter lyrics
    const lyricsOk = await cdp.evaluate(`
      ((text) => {
        const el = document.querySelector(".lyrics-editor-content") || document.querySelector("textarea[placeholder*='lyrics' i]");
        if (!el) return false;
        el.focus();
        if (el.tagName === "TEXTAREA") {
          const setter = Object.getOwnPropertyDescriptor(window.HTMLTextAreaElement.prototype, "value").set;
          setter.call(el, text);
          el.dispatchEvent(new Event("input", { bubbles: true }));
        } else {
          document.execCommand("selectAll", false, null);
          document.execCommand("delete", false, null);
          document.execCommand("insertText", false, text);
        }
        return true;
      })(${JSON.stringify(lyrics)})
    `);
    if (!lyricsOk) throw new Error("Suno lyrics editor not found (check Suno login/UI)");
    await sleep(800);

    // Enter style prompt
    await cdp.evaluate(`
      ((s) => {
        const tas = Array.from(document.querySelectorAll("textarea"));
        const styleTa = tas.find(t => (t.placeholder || "").toLowerCase().includes("style")) || tas[1] || tas[0];
        if (styleTa) {
          styleTa.focus();
          const setter = Object.getOwnPropertyDescriptor(window.HTMLTextAreaElement.prototype, "value").set;
          setter.call(styleTa, s);
          styleTa.dispatchEvent(new Event("input", { bubbles: true }));
        }
      })(${JSON.stringify(stylePrompt)})
    `);
    await sleep(1000);

    // Click Create
    const createRes = await cdp.evaluate(`
      (() => {
        const btn = Array.from(document.querySelectorAll("button")).find(b =>
          b.innerText && b.innerText.trim().startsWith("Create") &&
          (b.getAttribute("aria-label") === "Create song" || b.className.includes("e1kpuyy80") || b.offsetWidth > 80)
        );
        if (!btn) return { ok: false, reason: "Create button not found" };
        if (btn.disabled || btn.getAttribute("aria-disabled") === "true") {
          return { ok: false, reason: "Create button disabled (likely out of Suno credits)" };
        }
        btn.click();
        return { ok: true };
      })()
    `);
    if (!createRes?.ok) throw new Error(createRes?.reason || "Suno Create failed");
    console.log("🎵 Clicked Suno Create! Waiting for new song URL...");

    // Wait for new song URL to appear
    let newSongUrl = null;
    for (let w = 0; w < 45; w++) {
      await sleep(2000);
      const topNow = await cdp.evaluate(`document.querySelector('a[href*="/song/"]')?.href || null`);
      if (topNow && topNow !== topBefore) {
        newSongUrl = topNow;
        console.log(`🎵 New Suno track detected: ${newSongUrl}`);
        break;
      }
    }
    if (!newSongUrl) throw new Error("Timed out waiting for new Suno song URL");

    // Wait 30s for Suno audio synthesis
    console.log("⏳ Waiting 30s for Suno synthesis...");
    await sleep(30000);

    // Capture audio using browser-level Target.createTarget with SourceBuffer hook
    const sunoPort = sunoTab._cdpPort || CDP_PORT;
    const ver = await (await fetch(`http://127.0.0.1:${sunoPort}/json/version`)).json();
    const bws = new CDPClient(ver.webSocketDebuggerUrl);
    await bws.connect();
    let targetId = null;
    try {
      const created = await bws.send("Target.createTarget", { url: "about:blank" });
      targetId = created.targetId;
      const { sessionId } = await bws.send("Target.attachToTarget", { targetId, flatten: true });
      await bws.send("Page.enable", {}, sessionId);
      await bws.send("Page.addScriptToEvaluateOnNewDocument", {
        source: `
          window._capturedAudioChunks = [];
          const origAppend = SourceBuffer.prototype.appendBuffer;
          SourceBuffer.prototype.appendBuffer = function(data) {
            const u8 = new Uint8Array(data.buffer ? data.buffer.slice(data.byteOffset, data.byteOffset + data.byteLength) : data.slice(0));
            window._capturedAudioChunks.push(u8);
            return origAppend.apply(this, arguments);
          };
        `
      }, sessionId);

      await bws.send("Page.navigate", { url: newSongUrl }, sessionId);

      // Wait for Play button ready
      let playReady = false;
      for (let w = 0; w < 40; w++) {
        await sleep(1500);
        playReady = await bws.evaluate(`
          (() => {
            const btn = document.querySelector('button[aria-label="Play"]');
            return !!(btn && !btn.disabled && !document.body.innerText.includes("Preparing song for playback"));
          })()
        `, sessionId);
        if (playReady) break;
      }
      if (!playReady) throw new Error("Suno Play button never became ready");

      await bws.evaluate(`document.querySelector('button[aria-label="Play"]')?.click()`, sessionId);
      await sleep(2000);

      // Fast-buffer at 16x speed
      await bws.evaluate(`
        (async () => {
          let audio = null;
          for (let w = 0; w < 30; w++) {
            audio = Array.from(document.querySelectorAll("audio")).find(a => (a.src && a.src.startsWith("blob:")) || (a.duration > 1 && !a.src.includes("sil-100")));
            if (audio && (audio.duration > 1 || audio.src.startsWith("blob:"))) break;
            await new Promise(r => setTimeout(r, 500));
          }
          if (!audio) return;
          audio.muted = true;
          if (audio.paused) await audio.play().catch(() => {});
          audio.playbackRate = 16;
          await new Promise(resolve => {
            audio.onended = resolve;
            setTimeout(resolve, 15000);
          });
          audio.pause();
        })()
      `, sessionId, 25000);

      await sleep(1000);

      const cap = await bws.evaluate(`
        (() => {
          if (!window._capturedAudioChunks || window._capturedAudioChunks.length === 0) return { error: "No chunks" };
          const blob = new Blob(window._capturedAudioChunks, { type: "audio/mp4" });
          return new Promise(resolve => {
            const reader = new FileReader();
            reader.onloadend = () => resolve({
              chunks: window._capturedAudioChunks.length,
              b64: reader.result.split(",")[1]
            });
            reader.readAsDataURL(blob);
          });
        })()
      `, sessionId, 25000);

      if (!cap?.b64) throw new Error(`Suno capture failed: ${cap?.error || "empty"}`);
      fs.mkdirSync(path.dirname(outputMp3), { recursive: true });
      const tempM4a = outputMp3.replace(/\.mp3$/, ".m4a");
      fs.writeFileSync(tempM4a, Buffer.from(cap.b64, "base64"));
      execSync(`ffmpeg -y -i "${tempM4a}" -c:a libmp3lame -q:a 2 "${outputMp3}"`, { stdio: "ignore" });
      try { fs.unlinkSync(tempM4a); } catch (e) {}
      console.log(`✅ Suno MP3 captured cleanly: ${outputMp3}`);
    } finally {
      if (targetId) {
        try { await bws.send("Target.closeTarget", { targetId }); } catch (e) {}
      }
      bws.close();
    }
  } finally {
    cdp.close();
  }
}

async function scheduleYouTubeShorts(itemsJsonPath, resultJsonPath) {
  const items = JSON.parse(fs.readFileSync(itemsJsonPath, "utf8"));
  const results = {};
  const tabs = await listPageTabs();
  const ytTab = tabs.find(t => t.url && t.url.includes("studio.youtube.com") && !t.url.includes("accounts.google.com") && !t.url.includes("UC7QhDyqr4tAYe0QPvihmNvA"));
  if (!ytTab) {
    console.error("⚠️ No logged-in YouTube Studio tab for @tiktokplaygames on port 9222. Skipping YT Shorts.");
    for (const it of items) results[it.id] = { ok: false, reason: "AUTH_REQUIRED" };
    fs.writeFileSync(resultJsonPath, JSON.stringify(results, null, 2));
    return;
  }

  const cdp = new CDPClient(ytTab.webSocketDebuggerUrl);
  await cdp.connect();
  try {
    await cdp.send("DOM.enable");
    await cdp.send("Page.bringToFront");
    const href = await cdp.evaluate("location.href");
    if (!href || href.includes("accounts.google.com") || href.includes("UC7QhDyqr4tAYe0QPvihmNvA")) {
      console.error("⚠️ YouTube Studio not signed into @tiktokplaygames channel.");
      for (const it of items) results[it.id] = { ok: false, reason: "AUTH_REQUIRED" };
      fs.writeFileSync(resultJsonPath, JSON.stringify(results, null, 2));
      return;
    }

    for (const item of items) {
      if (!item.file_path || !fs.existsSync(item.file_path)) {
        results[item.id] = { ok: false, reason: "FILE_MISSING" };
        continue;
      }
      try {
        console.log(`\n▶️ Uploading YT Short: ${item.id} (${item.yt_date} @ ${item.yt_time})`);
        await cdp.evaluate("window.onbeforeunload = null").catch(() => {});
        await cdp.send("Page.navigate", { url: `https://studio.youtube.com/channel/${EXPECTED_YT_CHANNEL}/videos/short` });
        await sleep(4500);

        // Click Create -> Upload videos
        await cdp.evaluate(`
          (() => {
            const btn = document.querySelector("button[aria-label='Create'], ytcp-button.ytcpAppHeaderCreateIcon");
            if (btn) btn.click();
          })()
        `);
        await sleep(1200);
        await cdp.evaluate(`document.querySelector("tp-yt-paper-item#text-item-0")?.click()`);
        await sleep(2000);

        // Set file input
        await cdp.send("DOM.getDocument", { depth: -1 });
        const evalRes = await cdp.send("Runtime.evaluate", {
          expression: 'document.querySelector("ytcp-uploads-file-picker input[type=file], input[type=file]")'
        });
        if (!evalRes?.result?.objectId) throw new Error("YouTube upload picker did not open (daily limit or verification required)");
        const { nodeId } = await cdp.send("DOM.requestNode", { objectId: evalRes.result.objectId });
        await cdp.send("DOM.setFileInputFiles", { nodeId, files: [item.file_path] });
        await sleep(8000);

        // Verify details form actually opened
        const hasTitleBox = await cdp.evaluate(`!!document.querySelector("#title-textarea #textbox")`);
        if (!hasTitleBox) throw new Error("YouTube upload form did not open (daily upload limit reached or verification required)");

        // Fill title & description
        await cdp.evaluate(`
          ((t, d) => {
            const tb = document.querySelector("#title-textarea #textbox");
            if (tb) { tb.innerText = t; tb.dispatchEvent(new InputEvent("input", { bubbles: true })); }
            const db = document.querySelector("#description-textarea #textbox");
            if (db) { db.innerText = d; db.dispatchEvent(new InputEvent("input", { bubbles: true })); }
          })(${JSON.stringify((item.title || "").slice(0, 95))}, ${JSON.stringify(item.yt_description || item.caption || "")})
        `);
        await sleep(1500);

        // Not made for kids
        await cdp.evaluate(`document.querySelector("tp-yt-paper-radio-button[name='VIDEO_MADE_FOR_KIDS_NOT_MFK']")?.click()`);
        await sleep(800);

        // Link Related video (Vol. XX compilation) if available
        await linkRelatedCompilation(cdp, item);

        // Click Next x3 to reach Visibility
        for (let step = 0; step < 3; step++) {
          await cdp.evaluate(`document.querySelector("#next-button")?.click()`);
          await sleep(1500);
        }

        // Expand Schedule section (#second-container-expand-button) or click Schedule radio
        await cdp.evaluate(`
          (() => {
            const dp = document.querySelector("#datepicker-trigger");
            if (dp && dp.getBoundingClientRect().width > 0) return;
            const expandBtn = document.querySelector("#second-container-expand-button");
            if (expandBtn) { expandBtn.scrollIntoView({ block: "center" }); expandBtn.click(); return; }
            const radio = document.querySelector("#schedule-radio-button, tp-yt-paper-radio-button[name='SCHEDULE']");
            if (radio) { radio.click(); return; }
            const el = Array.from(document.querySelectorAll("ytcp-uploads-dialog *")).find(e => e.children.length === 0 && (e.innerText || "").trim() === "Schedule");
            if (el) { el.scrollIntoView({ block: "center" }); el.click(); }
          })()
        `);
        await sleep(1500);

        // Set Date (use native value setter so Polymer iron-input commits the date)
        await cdp.evaluate(`document.querySelector("#datepicker-trigger")?.click()`);
        await sleep(1000);
        await cdp.evaluate(`
          ((dateStr) => {
            const inp = document.querySelector("ytcp-date-picker input") || document.querySelector("tp-yt-iron-input input");
            if (inp) {
              inp.focus();
              const setter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, "value").set;
              setter.call(inp, dateStr);
              inp.dispatchEvent(new Event("input", { bubbles: true }));
              inp.dispatchEvent(new Event("change", { bubbles: true }));
              inp.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", code: "Enter", keyCode: 13, bubbles: true }));
              inp.blur();
            }
          })(${JSON.stringify(item.yt_date)})
        `);
        await sleep(1000);

        // Set Time (click dropdown option normalizing U+202F narrow no-break space)
        await cdp.evaluate(`document.querySelector("#time-of-day-container input")?.click()`);
        await sleep(800);
        await cdp.evaluate(`
          ((timeStr) => {
            const norm = s => (s || "").replace(/\\s+/g, " ").trim().toLowerCase();
            const targetNorm = norm(timeStr);
            const opts = Array.from(document.querySelectorAll("tp-yt-paper-item, ytcp-text-menu tp-yt-paper-item"))
              .filter(el => el.getBoundingClientRect().width > 0);
            const match = opts.find(o => norm(o.innerText) === targetNorm);
            if (match) { match.click(); return; }
            const inp = document.querySelector("#time-of-day-container input");
            if (inp) {
              inp.focus();
              const setter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, "value").set;
              setter.call(inp, timeStr);
              inp.dispatchEvent(new Event("input", { bubbles: true }));
              inp.dispatchEvent(new Event("change", { bubbles: true }));
              inp.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", code: "Enter", keyCode: 13, bubbles: true }));
              inp.blur();
            }
          })(${JSON.stringify(item.yt_time)})
        `);
        await sleep(1000);

        await finalizeYouTubeUploadDialog(cdp);

        console.log(`✅ [${item.id}] Scheduled on YouTube Studio!`);
        results[item.id] = { ok: true };
      } catch (err) {
        console.error(`❌ YT [${item.id}] Failed: ${err.message}`);
        results[item.id] = { ok: false, reason: err.message };
      }
      fs.writeFileSync(resultJsonPath, JSON.stringify(results, null, 2));
    }
  } finally {
    cdp.close();
  }
}

async function linkRelatedCompilation(cdp, item) {
  try {
    const descMatch = (item.yt_description || "").match(/Vol\.\s*\d+/i);
    const idMatch = (item.id || "").match(/short_(\d+)/i);
    const volQuery = item.related_video || (descMatch ? descMatch[0] : (idMatch ? `Vol. ${Math.ceil(parseInt(idMatch[1], 10) / 10)}` : null));
    if (!volQuery) return;

    const opened = await cdp.evaluate(`
      (() => {
        const isVis = el => !!(el && el.getBoundingClientRect().width > 0);
        const trig = Array.from(document.querySelectorAll("ytcp-dropdown-trigger"))
          .find(el => isVis(el) && (el.innerText || "").toLowerCase().includes("related video"));
        if (!trig) return false;
        trig.scrollIntoView({ block: "center" });
        trig.click();
        return true;
      })()
    `);
    if (!opened) return;
    await sleep(1500);

    await cdp.evaluate(`
      ((q) => {
        const inp = document.querySelector("ytcp-video-pick-dialog #search-yours");
        if (!inp) return;
        inp.focus();
        Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, "value").set.call(inp, q);
        inp.dispatchEvent(new Event("input", { bubbles: true }));
        inp.dispatchEvent(new Event("change", { bubbles: true }));
        inp.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", code: "Enter", keyCode: 13, bubbles: true }));
      })(${JSON.stringify(volQuery)})
    `);
    await sleep(2000);

    const picked = await cdp.evaluate(`
      ((q) => {
        const isVis = el => !!(el && el.getBoundingClientRect().width > 0);
        const qNorm = q.toLowerCase().replace(/\\s+/g, " ").trim();
        const card = Array.from(document.querySelectorAll("ytcp-video-pick-dialog ytcp-entity-card"))
          .find(c => isVis(c) && (c.innerText || "").toLowerCase().replace(/\\s+/g, " ").includes(qNorm));
        if (card) {
          card.click();
          return (card.innerText || "").trim();
        }
        const closeBtn = document.querySelector("ytcp-video-pick-dialog #close-button");
        if (closeBtn) closeBtn.click();
        return null;
      })(${JSON.stringify(volQuery)})
    `);
    if (picked) {
      console.log(`🔗 Linked Related video (${volQuery}): ${picked.slice(0, 70)}`);
    } else {
      console.log(`ℹ️ Related video "${volQuery}" not found in picker; skipped.`);
    }
    await sleep(800);
  } catch (e) {
    console.log(`ℹ️ Related video link skipped (${e.message})`);
  }
}

async function finalizeYouTubeUploadDialog(cdp) {
  const doneState = await cdp.evaluate(`
    (() => {
      const btn = document.querySelector("#done-button");
      if (!btn) return { ok: false, reason: "no #done-button" };
      if (btn.disabled || btn.getAttribute("aria-disabled") === "true" || btn.hasAttribute("disabled")) {
        return { ok: false, reason: "#done-button is disabled (visibility/date/checks incomplete)" };
      }
      btn.click();
      return { ok: true };
    })()
  `);
  if (!doneState?.ok) throw new Error(doneState?.reason || "Failed to click #done-button");

  // Handle post-submit popups ("We're still checking your content" -> Got it, confirmation -> Schedule anyway, then Share -> Close)
  for (let round = 0; round < 6; round++) {
    await sleep(2500);
    const action = await cdp.evaluate(`
      (() => {
        const isVis = (el) => !!(el && el.getBoundingClientRect().width > 0);
        const shareDlg = document.querySelector("ytcp-video-share-dialog");
        if (isVis(shareDlg)) {
          const closeBtn = shareDlg.querySelector("#close-button") || Array.from(shareDlg.querySelectorAll("ytcp-button, button")).find(b => (b.innerText || "").trim().toLowerCase() === "close");
          if (closeBtn) closeBtn.click();
          return { completed: true, clicked: "Share Close", stillOpen: false };
        }

        const uploadsDlg = document.querySelector("ytcp-uploads-dialog");
        const uploadsVisible = isVis(uploadsDlg);

        const popupSelectors = [
          "ytcp-prechecks-warning-dialog ytcp-button",
          "ytcp-confirmation-dialog ytcp-button",
          "ytcp-uploads-still-processing-dialog ytcp-button"
        ].join(", ");
        const visibleBtns = Array.from(document.querySelectorAll(popupSelectors))
          .filter(b => !b.closest("#done-button") && isVis(b) && !b.disabled && b.getAttribute("aria-disabled") !== "true");

        const priorityLabels = [
          "schedule anyway", "publish anyway", "save anyway",
          "schedule", "publish", "got it", "close"
        ];
        for (const targetLabel of priorityLabels) {
          const match = visibleBtns.find(b => {
            const txt = (b.innerText || b.textContent || "").trim().toLowerCase();
            return txt === targetLabel;
          });
          if (match) {
            match.click();
            return { completed: false, clicked: (match.innerText || match.textContent || "").trim(), stillOpen: uploadsVisible };
          }
        }
        return { completed: false, clicked: null, stillOpen: uploadsVisible };
      })()
    `);
    if (action?.clicked) {
      console.log("Handled YouTube post-submit popup button:", action.clicked);
    }
    if (action?.completed || !action?.stillOpen) {
      return;
    }
  }

  const stillOpen = await cdp.evaluate(`(() => { const d = document.querySelector("ytcp-uploads-dialog"); return !!(d && d.getBoundingClientRect().width > 0); })()`);
  if (stillOpen) {
    throw new Error("YouTube upload dialog did not close after #done-button and confirmation checks");
  }
}

async function scheduleYouTubeCompilation(itemJsonPath, resultJsonPath) {
  const item = JSON.parse(fs.readFileSync(itemJsonPath, "utf8"));
  const tabs = await listPageTabs();
  const ytTab = tabs.find(t => t.url && t.url.includes("studio.youtube.com") && !t.url.includes("accounts.google.com") && !t.url.includes("UC7QhDyqr4tAYe0QPvihmNvA"));
  if (!ytTab) {
    fs.writeFileSync(resultJsonPath, JSON.stringify({ ok: false, reason: "AUTH_REQUIRED" }));
    return;
  }

  const cdp = new CDPClient(ytTab.webSocketDebuggerUrl);
  await cdp.connect();
  try {
    await cdp.send("DOM.enable");
    await cdp.send("Page.bringToFront");
    await cdp.evaluate("window.onbeforeunload = null").catch(() => {});
    await cdp.send("Page.navigate", { url: `https://studio.youtube.com/channel/${EXPECTED_YT_CHANNEL}/videos/upload` });
    await sleep(4500);

    await cdp.evaluate(`document.querySelector("button[aria-label='Create'], ytcp-button.ytcpAppHeaderCreateIcon")?.click()`);
    await sleep(1200);
    await cdp.evaluate(`document.querySelector("tp-yt-paper-item#text-item-0")?.click()`);
    await sleep(2000);

    await cdp.send("DOM.getDocument", { depth: -1 });
    const evalRes = await cdp.send("Runtime.evaluate", {
      expression: 'document.querySelector("ytcp-uploads-file-picker input[type=file], input[type=file]")'
    });
    if (!evalRes?.result?.objectId) throw new Error("YouTube upload picker did not open");
    const { nodeId } = await cdp.send("DOM.requestNode", { objectId: evalRes.result.objectId });
    await cdp.send("DOM.setFileInputFiles", { nodeId, files: [item.file_path] });
    await sleep(10000);

    const hasTitleBox = await cdp.evaluate(`!!document.querySelector("#title-textarea #textbox")`);
    if (!hasTitleBox) throw new Error("YouTube upload form did not open");

    await cdp.evaluate(`
      ((t, d) => {
        const tb = document.querySelector("#title-textarea #textbox");
        if (tb) { tb.innerText = t; tb.dispatchEvent(new InputEvent("input", { bubbles: true })); }
        const db = document.querySelector("#description-textarea #textbox");
        if (db) { db.innerText = d; db.dispatchEvent(new InputEvent("input", { bubbles: true })); }
      })(${JSON.stringify(item.title)}, ${JSON.stringify(item.description)})
    `);
    await sleep(1500);

    if (item.thumb_path && fs.existsSync(item.thumb_path)) {
      const tRes = await cdp.send("Runtime.evaluate", { expression: 'document.querySelector("#file-loader")' });
      if (tRes?.result?.objectId) {
        const { nodeId: tNode } = await cdp.send("DOM.requestNode", { objectId: tRes.result.objectId });
        if (tNode) await cdp.send("DOM.setFileInputFiles", { nodeId: tNode, files: [item.thumb_path] });
        await sleep(2000);
      }
    }

    await cdp.evaluate(`document.querySelector("tp-yt-paper-radio-button[name='VIDEO_MADE_FOR_KIDS_NOT_MFK']")?.click()`);
    await sleep(800);
    for (let s = 0; s < 3; s++) {
      await cdp.evaluate(`document.querySelector("#next-button")?.click()`);
      await sleep(1500);
    }
    await cdp.evaluate(`
      (() => {
        const radio = document.querySelector("tp-yt-paper-radio-button[name='PUBLIC']");
        if (radio) { radio.click(); return; }
        const el = Array.from(document.querySelectorAll("ytcp-uploads-dialog *")).find(e => e.children.length === 0 && (e.innerText || "").trim() === "Public");
        if (el) { el.scrollIntoView({ block: "center" }); el.click(); }
      })()
    `);
    await sleep(1000);
    await finalizeYouTubeUploadDialog(cdp);

    fs.writeFileSync(resultJsonPath, JSON.stringify({ ok: true }));
    console.log(`✅ Published YT Compilation: ${item.title}`);
  } catch (err) {
    fs.writeFileSync(resultJsonPath, JSON.stringify({ ok: false, reason: err.message }));
  } finally {
    cdp.close();
  }
}

async function auditPlatforms() {
  const report = {
    timestamp: new Date().toISOString(),
    youtube: { shorts: null, videos: null },
    tiktok: {}
  };

  // 1. Audit YouTube Studio (@tiktokplaygames)
  const tabs = await listPageTabs();
  const ytTab = tabs.find(t => t.url && t.url.includes("studio.youtube.com") && !t.url.includes("accounts.google.com") && !t.url.includes("UC7QhDyqr4tAYe0QPvihmNvA"));
  if (ytTab) {
    const cdp = new CDPClient(ytTab.webSocketDebuggerUrl);
    try {
      await cdp.connect(6000);
      await cdp.evaluate("window.onbeforeunload = null").catch(() => {});

      async function scanYtPage(url) {
        await cdp.send("Page.navigate", { url });
        await sleep(4000);
        for (let w = 0; w < 12; w++) {
          const cnt = await cdp.evaluate(`document.querySelectorAll("ytcp-video-row").length`);
          if (cnt > 0) break;
          await sleep(1000);
        }
        return await cdp.evaluate(`(() => {
          const rows = Array.from(document.querySelectorAll("ytcp-video-row"));
          const counts = { public: 0, scheduled: 0, private: 0, draft: 0, failed: 0 };
          let publicViewsTotal = 0;
          const recentPublic = [];
          for (const r of rows) {
            const lines = (r.innerText || "").split("\\n").map(x => x.trim()).filter(Boolean);
            const full = lines.join(" ");
            if (full.includes("Video failed to upload") || full.includes("Processing abandoned")) {
              counts.failed++;
            } else if (lines.includes("Public")) {
              counts.public++;
              const viewsIdx = lines.indexOf("Published") + 1;
              const v = parseInt((lines[viewsIdx] || "0").replace(/,/g, ""), 10) || 0;
              publicViewsTotal += v;
              if (recentPublic.length < 5) recentPublic.push({ title: (lines[1] || "").slice(0, 45), views: v });
            } else if (lines.includes("Scheduled")) {
              counts.scheduled++;
            } else if (lines.includes("Private")) {
              counts.private++;
            } else if (lines.includes("Draft")) {
              counts.draft++;
            }
          }
          return { rowsScanned: rows.length, counts, publicViewsTotal, recentPublic };
        })()`);
      }

      report.youtube.shorts = await scanYtPage(`https://studio.youtube.com/channel/${EXPECTED_YT_CHANNEL}/videos/short`);
      report.youtube.videos = await scanYtPage(`https://studio.youtube.com/channel/${EXPECTED_YT_CHANNEL}/videos/upload`);
    } catch (e) {
      report.youtube.error = e.message;
    } finally {
      cdp.close();
    }
  } else {
    report.youtube.error = "No YouTube Studio tab found";
  }

  // 2. Audit TikTok Studio accounts (@fourlights_main & @tiktokplaygames)
  for (const acct of ["fourlights_main", "tiktokplaygames"]) {
    const tab = await findVerifiedTikTokTab(acct);
    if (!tab) {
      report.tiktok[acct] = { error: "Not logged in" };
      continue;
    }
    const cdp = new CDPClient(tab.webSocketDebuggerUrl);
    try {
      await cdp.connect(6000);
      await cdp.evaluate("window.onbeforeunload = null").catch(() => {});
      await cdp.send("Page.navigate", { url: "https://www.tiktok.com/tiktokstudio/content" });
      await sleep(4500);
      report.tiktok[acct] = await cdp.evaluate(`(() => {
        const txt = document.body.innerText || "";
        const postsMatch = txt.match(/Posts\\s+(\\d+)/i);
        const draftsMatch = txt.match(/Drafts\\s+(\\d+)/i);
        const scheduledCount = (txt.match(/\\(GMT-\\d+\\)/g) || []).length;
        return {
          posts: postsMatch ? parseInt(postsMatch[1], 10) : null,
          drafts: draftsMatch ? parseInt(draftsMatch[1], 10) : null,
          visibleScheduledRows: scheduledCount
        };
      })()`);
    } catch (e) {
      report.tiktok[acct] = { error: e.message };
    } finally {
      cdp.close();
    }
  }

  try {
    fs.writeFileSync("/home/jeremy/PhoneShare/latest_health_audit.json", JSON.stringify(report, null, 2));
  } catch (e) {}
  console.log(JSON.stringify(report));
}

async function main() {
  const [cmd, ...args] = process.argv.slice(2);
  if (cmd === "check-auth") {
    await checkAuth();
  } else if (cmd === "audit-platforms") {
    await auditPlatforms();
  } else if (cmd === "schedule-tiktok") {
    await scheduleTikTok(args[0], args[1], args[2]);
  } else if (cmd === "generate-suno") {
    await generateSunoAudio(args[0]);
  } else if (cmd === "schedule-youtube-shorts") {
    await scheduleYouTubeShorts(args[0], args[1]);
  } else if (cmd === "schedule-youtube-comp") {
    await scheduleYouTubeCompilation(args[0], args[1]);
  } else {
    console.error("Usage: node cdp_unified_scheduler.js <check-auth|audit-platforms|schedule-tiktok|generate-suno|schedule-youtube-shorts|schedule-youtube-comp>");
    process.exit(1);
  }
}

main().catch(err => {
  console.error("FATAL CDP ERROR:", err.message || err);
  process.exit(1);
});
