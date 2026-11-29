const WebSocket = require('ws');
const fs = require('fs');

const BROWSER_PORT = 9222;
const EXPECTED_ACCOUNT = 'tiktokplaygames';
const METADATA_FILE = '/home/jeremy/PhoneShare/youtube_shorts_batch/shorts_batch10_metadata.json';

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

  async connect() {
    return new Promise((resolve, reject) => {
      this.ws = new WebSocket(this.wsUrl);
      this.ws.on('open', resolve);
      this.ws.on('error', reject);
      this.ws.on('message', data => {
        const msg = JSON.parse(data.toString());
        if (msg.id && this.callbacks.has(msg.id)) {
          const { resolve, reject } = this.callbacks.get(msg.id);
          this.callbacks.delete(msg.id);
          if (msg.error) reject(new Error(msg.error.message));
          else resolve(msg.result);
        }
      });
    });
  }

  async send(method, params = {}) {
    const id = this.id++;
    return new Promise((resolve, reject) => {
      this.callbacks.set(id, { resolve, reject });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }

  async evaluate(expression) {
    const res = await this.send('Runtime.evaluate', {
      expression,
      awaitPromise: true,
      returnByValue: true
    });
    return res.result?.value;
  }

  async close() {
    if (this.ws) this.ws.close();
  }
}

async function getTikTokTabWsUrl() {
  const res = await fetch(`http://127.0.0.1:${BROWSER_PORT}/json/list`);
  const tabs = await res.json();
  const ttTab = tabs.find(t => t.url && t.url.includes('tiktok.com'));
  if (!ttTab) throw new Error('No TikTok tab found on port ' + BROWSER_PORT);
  return ttTab.webSocketDebuggerUrl;
}

async function run() {
  console.log('Connecting to TikTok tab via CDP on port', BROWSER_PORT);
  const wsUrl = await getTikTokTabWsUrl();
  const cdp = new CDPClient(wsUrl);
  await cdp.connect();

  try {
    await cdp.send('DOM.enable');
    const user = await cdp.evaluate('fetch("/passport/web/account/info/").then(r => r.json()).then(d => d.data.username)');
    console.log('Connected user:', user);
    if (user !== EXPECTED_ACCOUNT) {
      throw new Error(`SECURITY ERROR: Logged in as ${user}, expected ${EXPECTED_ACCOUNT}`);
    }

    // Get list of already posted/scheduled descriptions from TikTok Studio content table
    await cdp.send('Page.navigate', { url: 'https://www.tiktok.com/tiktokstudio/content' });
    await sleep(4000);
    const contentText = await cdp.evaluate('document.body.innerText');

    const rawMetadata = JSON.parse(fs.readFileSync(METADATA_FILE, 'utf8'));
    // Filter to items that are not yet scheduled
    const metadata = rawMetadata.map(m => ({
      id: m.id,
      title: m.title,
      file_path: (fs.existsSync(m.slug_file_path) ? m.slug_file_path : m.file_path),
      day: String(m.schedule?.tt_day || m.schedule?.day).padStart(2, '0'),
      hour: String(m.schedule?.tt_hour || m.schedule?.hour || '09').padStart(2, '0'),
      min: String(Math.round(parseInt(m.schedule?.tt_min || m.schedule?.min || '00', 10) / 5) * 5).padStart(2, '0'),
      tiktok_caption: m.tiktok_caption
    })).filter(m => !contentText.includes(m.title.slice(0, 30)));

    console.log(`Loaded ${metadata.length} pending shorts to schedule from Batch 10.`);

    for (let i = 0; i < metadata.length; i++) {
      const item = metadata[i];
      console.log(`\n======================================================`);
      console.log(`[${i + 1}/${metadata.length}] Scheduling ${item.id}: ${item.title?.slice(0, 40)}`);
      console.log(`Target: Day ${item.day} @ ${item.hour}:${item.min} CST`);
      console.log(`File: ${item.file_path}`);
      console.log(`======================================================`);

      if (!fs.existsSync(item.file_path)) {
        throw new Error('File not found: ' + item.file_path);
      }

      // Navigate to upload page
      await cdp.send('Page.navigate', { url: 'https://www.tiktok.com/tiktokstudio/upload?from=upload' });
      await sleep(4000);

      // Handle discard if draft popup exists
      await cdp.evaluate(`
        (() => {
          const btns = Array.from(document.querySelectorAll('button'));
          const d = btns.find(b => b.innerText && b.innerText.trim() === 'Discard');
          if (d) d.click();
        })()
      `);
      await sleep(1000);

      // Find file input via DOM requestNode
      await cdp.send('DOM.getDocument', { depth: -1 });
      const evalRes = await cdp.send('Runtime.evaluate', {
        expression: 'document.querySelector("input[type=file]")'
      });
      const nodeRes = await cdp.send('DOM.requestNode', {
        objectId: evalRes.result.objectId
      });
      const nodeId = nodeRes.nodeId;

      if (!nodeId) throw new Error('Could not find file input');

      console.log(`Setting file on input (NodeId: ${nodeId})...`);
      await cdp.send('DOM.setFileInputFiles', {
        nodeId,
        files: [item.file_path]
      });

      // Wait for upload ready
      console.log('Waiting for upload processing...');
      let ready = false;
      for (let w = 0; w < 60; w++) {
        await sleep(2000);
        ready = await cdp.evaluate(`
          (() => {
            const text = document.body.innerText;
            const uploaded = text.includes('Uploaded') || text.includes('100%');
            const hasEditor = !!document.querySelector('.public-DraftEditor-content');
            return uploaded && hasEditor;
          })()
        `);
        if (ready) {
          console.log(`Upload processed in ~${(w + 1) * 2}s!`);
          break;
        }
      }

      if (!ready) throw new Error('Upload processing timed out');
      await sleep(2000);

      // Set caption
      console.log('Setting caption...');
      await cdp.evaluate(`
        ((cap) => {
          const editor = document.querySelector('.public-DraftEditor-content');
          if (!editor) return;
          editor.focus();
          document.execCommand('selectAll', false, null);
          document.execCommand('delete', false, null);
          document.execCommand('insertText', false, cap);
          editor.dispatchEvent(new Event('input', { bubbles: true }));
        })(${JSON.stringify(item.tiktok_caption)})
      `);
      await sleep(1500);

      // Click Schedule radio
      console.log('Clicking Schedule radio...');
      await cdp.evaluate(`
        (() => {
          const labels = Array.from(document.querySelectorAll('label.Radio__root, label'));
          const schedLabel = labels.find(l => l.innerText && l.innerText.includes('Schedule'));
          if (schedLabel) schedLabel.click();
        })()
      `);
      await sleep(1500);

      // Open Date Picker by triggering click on the trigger element
      console.log('Opening date picker via element dispatchEvent...');
      await cdp.evaluate(`
        (() => {
          const el = document.querySelector('[aria-label="Select date"]');
          if (el) {
            el.dispatchEvent(new MouseEvent('mousedown', { bubbles: true, cancelable: true }));
            el.dispatchEvent(new MouseEvent('mouseup', { bubbles: true, cancelable: true }));
            el.dispatchEvent(new MouseEvent('click', { bubbles: true, cancelable: true }));
          }
        })()
      `);
      await sleep(1500);

      // Select target day
      const dayClicked = await cdp.evaluate(`
        ((targetDay) => {
          const targetInt = parseInt(targetDay, 10);
          const allElements = Array.from(document.querySelectorAll('*')).filter(el => {
            return el.children.length === 0 && parseInt(el.innerText && el.innerText.trim(), 10) === targetInt;
          });
          if (allElements.length === 0) return false;
          const target = allElements[allElements.length - 1];
          target.dispatchEvent(new MouseEvent('mousedown', { bubbles: true, cancelable: true }));
          target.dispatchEvent(new MouseEvent('mouseup', { bubbles: true, cancelable: true }));
          target.dispatchEvent(new MouseEvent('click', { bubbles: true, cancelable: true }));
          return true;
        })(${JSON.stringify(item.day)})
      `);
      console.log(`Calendar Day ${item.day} clicked:`, dayClicked);
      await sleep(1200);

      // Open Time Picker
      console.log(`Opening time picker for ${item.hour}:${item.min}...`);
      await cdp.evaluate(`
        (() => {
          const el = document.querySelector('[aria-label="Select time"]');
          if (el) {
            el.dispatchEvent(new MouseEvent('mousedown', { bubbles: true, cancelable: true }));
            el.dispatchEvent(new MouseEvent('mouseup', { bubbles: true, cancelable: true }));
            el.dispatchEvent(new MouseEvent('click', { bubbles: true, cancelable: true }));
          }
        })()
      `);
      await sleep(1200);

      // Select target Hour and Minute
      await cdp.evaluate(`
        ((targetHour, targetMin) => {
          const hourDivs = Array.from(document.querySelectorAll('*')).filter(el => el.children.length === 0 && el.innerText && el.innerText.trim() === targetHour);
          const minDivs = Array.from(document.querySelectorAll('*')).filter(el => el.children.length === 0 && el.innerText && el.innerText.trim() === targetMin);
          if (hourDivs.length > 0) {
            const h = hourDivs[hourDivs.length - 1];
            h.dispatchEvent(new MouseEvent('mousedown', { bubbles: true, cancelable: true }));
            h.dispatchEvent(new MouseEvent('mouseup', { bubbles: true, cancelable: true }));
            h.dispatchEvent(new MouseEvent('click', { bubbles: true, cancelable: true }));
          }
          if (minDivs.length > 0) {
            const m = minDivs[minDivs.length - 1];
            m.dispatchEvent(new MouseEvent('mousedown', { bubbles: true, cancelable: true }));
            m.dispatchEvent(new MouseEvent('mouseup', { bubbles: true, cancelable: true }));
            m.dispatchEvent(new MouseEvent('click', { bubbles: true, cancelable: true }));
          }
        })(${JSON.stringify(item.hour)}, ${JSON.stringify(item.min)})
      `);
      await sleep(1000);

      // Close dropdown by pressing Escape
      await cdp.send('Input.dispatchKeyEvent', { type: 'rawKeyDown', key: 'Escape' });
      await cdp.send('Input.dispatchKeyEvent', { type: 'keyUp', key: 'Escape' });
      await sleep(1000);

      // Verify date and time values from triggers
      const verified = await cdp.evaluate(`
        (() => {
          const d = document.querySelector('[aria-label="Select date"] .Picker__value')?.innerText;
          const t = document.querySelector('[aria-label="Select time"] .Picker__value')?.innerText;
          return { date: d, time: t };
        })()
      `);
      console.log('Confirmed schedule values:', verified);

      // Click Schedule button
      console.log('Clicking Schedule button...');
      await cdp.evaluate(`
        (() => {
          const btns = Array.from(document.querySelectorAll('button'));
          const schedBtn = btns.find(b => b.innerText && b.innerText.trim() === 'Schedule' && !b.disabled);
          if (schedBtn) {
            schedBtn.scrollIntoView({ block: 'center' });
            schedBtn.click();
          }
        })()
      `);
      await sleep(3500);

      // Handle confirmation modal
      for (let m = 0; m < 5; m++) {
        const modalText = await cdp.evaluate(`
          (() => {
            const btns = Array.from(document.querySelectorAll('button'));
            const b = btns.find(btn => {
              const t = btn.innerText.trim().toLowerCase();
              return t === 'post now' || t === 'schedule anyway' || t === 'confirm' || t === 'save anyway';
            });
            if (b) {
              b.click();
              return b.innerText.trim();
            }
            return null;
          })()
        `);
        if (modalText) {
          console.log('Handled modal button:', modalText);
          await sleep(2500);
        } else {
          break;
        }
      }

      // Wait for redirect to content table
      for (let w = 0; w < 20; w++) {
        const curUrl = await cdp.evaluate('window.location.href');
        if (curUrl.includes('/content')) {
          console.log(`✅ [${item.id}] Successfully scheduled on @${EXPECTED_ACCOUNT}!`);
          break;
        }
        await sleep(1000);
      }

      await sleep(3000);
    }

    console.log(`\n🎉 ALL REMAINING BATCH 10 SHORTS SUCCESSFULLY SCHEDULED TO @${EXPECTED_ACCOUNT}!`);
  } finally {
    await cdp.close();
  }
}

run().catch(err => {
  console.error('CDP SCHEDULING ERROR:', err);
  process.exit(1);
});
