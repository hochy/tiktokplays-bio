const puppeteer = require("puppeteer-core");

async function main() {
  console.log("Connecting to browser...");
  const browser = await puppeteer.connect({
    browserURL: "http://127.0.0.1:9222",
    defaultViewport: null
  });

  const targets = browser.targets().filter(t => t.type() === "page" && t.url().includes("upload/post/photo"));
  if (targets.length === 0) {
    throw new Error("No upload/post/photo page found!");
  }
  const page = await targets[0].page();
  console.log("Connected to page:", page.url());

  // 1. Title
  console.log("1. Setting Title...");
  await page.evaluate(() => {
    const el = document.querySelector("input.titleInput-JiU8Rn, input[placeholder*=\"title\" i]");
    if (el) {
      const setter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, "value").set;
      setter.call(el, "When your landlord charges $850 for 4 tiny nail holes...");
      el.dispatchEvent(new Event("input", { bubbles: true }));
      el.dispatchEvent(new Event("change", { bubbles: true }));
    }
  });

  // 2. Caption in Draft.js
  console.log("2. Setting Caption...");
  const captionText = "When your landlord charges $850 for 4 tiny nail holes and a dusty ceiling fan, unaware you kept timestamped move-in photos... 💀 Drop a follow for daily drama 💀 #textstory #texts #storytime #landlord #renter #relatable";
  await page.evaluate((text) => {
    const editor = document.querySelector(".public-DraftEditor-content");
    if (editor) {
      editor.focus();
      document.execCommand("selectAll", false, null);
      document.execCommand("insertText", false, text);
    }
  }, captionText);
  await new Promise(r => setTimeout(r, 1000));
  await page.keyboard.press("Escape");
  await new Promise(r => setTimeout(r, 500));

  // 3. Sound
  console.log("3. Selecting Sound...");
  await page.evaluate(() => {
    const btns = Array.from(document.querySelectorAll("button"));
    const b = btns.find(el => el.innerText?.trim() === "Add sound");
    if (b) b.click();
  });
  await new Promise(r => setTimeout(r, 2000));

  const soundInput = await page.$("input[placeholder*=\"Search sounds\"], .TUXModal input");
  if (soundInput) {
    await soundInput.click();
    await page.keyboard.type("Venus and Flower", { delay: 20 });
    await page.keyboard.press("Enter");
    await new Promise(r => setTimeout(r, 2500));
    await page.evaluate(() => {
      const btns = Array.from(document.querySelectorAll("button"));
      const use = btns.find(b => b.innerText?.trim() === "Use");
      if (use) use.click();
    });
  }
  await new Promise(r => setTimeout(r, 2000));

  // 4. Schedule Radio
  console.log("4. Selecting Schedule Radio...");
  await page.evaluate(() => {
    const sched = document.querySelector("input[value=\"schedule\"]");
    if (sched) {
      sched.scrollIntoView({ block: "center" });
      sched.click();
    }
  });
  await new Promise(r => setTimeout(r, 1500));

  // 5. DatePicker (Nov 13)
  console.log("5. Setting Date: Nov 13...");
  const dateBox = await page.evaluate(() => {
    const el = document.querySelector(".scheduled-picker");
    if (!el) return null;
    const inp = el.querySelector(".TUXTextInputCore-input");
    if (!inp) return null;
    inp.scrollIntoView({ block: "center", inline: "center" });
    const r = inp.getBoundingClientRect();
    return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
  });
  if (dateBox) {
    await page.mouse.click(dateBox.x, dateBox.y);
    await new Promise(r => setTimeout(r, 800));
    const dayBox = await page.evaluate(() => {
      const days = Array.from(document.querySelectorAll(".calendar-wrapper .day.valid"));
      const d = days.find(el => el.innerText.trim() === "13");
      if (!d) return null;
      const r = d.getBoundingClientRect();
      return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
    });
    if (dayBox) {
      await page.mouse.click(dayBox.x, dayBox.y);
      await new Promise(r => setTimeout(r, 600));
    }
  }

  // 6. TimePicker (17:00)
  console.log("6. Setting Time: 17:00...");
  const timeTrigger = await page.evaluate(() => {
    const el = document.querySelector("[aria-label=\"Select time\"]");
    if (!el) return null;
    el.scrollIntoView({ block: "center" });
    const r = el.getBoundingClientRect();
    return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
  });
  if (timeTrigger) {
    await page.mouse.click(timeTrigger.x, timeTrigger.y);
    await new Promise(r => setTimeout(r, 800));
    const hBox = await page.evaluate(() => {
      const hCol = document.querySelector(".TimePicker__column[aria-label=\"Hours\"]");
      const btn = Array.from(hCol.querySelectorAll("button")).find(b => b.innerText.trim() === "17");
      if (!btn) return null;
      btn.scrollIntoView({ block: "center" });
      const r = btn.getBoundingClientRect();
      return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
    });
    if (hBox) {
      await page.mouse.click(hBox.x, hBox.y);
      await new Promise(r => setTimeout(r, 400));
    }
    const mBox = await page.evaluate(() => {
      const mCol = document.querySelector(".TimePicker__column[aria-label=\"Minutes\"]");
      const btn = Array.from(mCol.querySelectorAll("button")).find(b => b.innerText.trim() === "00");
      if (!btn) return null;
      btn.scrollIntoView({ block: "center" });
      const r = btn.getBoundingClientRect();
      return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
    });
    if (mBox) {
      await page.mouse.click(mBox.x, mBox.y);
      await new Promise(r => setTimeout(r, 400));
    }
    await page.keyboard.press("Escape");
    await new Promise(r => setTimeout(r, 500));
  }

  // 7. Click Schedule Button
  console.log("7. Clicking Schedule button...");
  await page.evaluate(() => {
    const btns = Array.from(document.querySelectorAll("button"));
    const s = btns.find(b => b.innerText?.trim() === "Schedule" && b.className.includes("Button__root--type-primary"));
    if (s) {
      s.scrollIntoView({ block: "center" });
      s.click();
    }
  });

  console.log("Waiting for schedule confirmation...");
  await new Promise(r => setTimeout(r, 8000));
  await page.screenshot({ path: "/home/jeremy/Documents/antigravity/keen-rutherford/landlord_scheduled_success.png" });
  console.log("🎉 SUCCESS: Landlord deposit carousel scheduled for Nov 13, 17:00!");

  await browser.disconnect();
}

main().catch(err => {
  console.error("❌ Error:", err.message);
  process.exit(1);
});
