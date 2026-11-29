const puppeteer = require("puppeteer-core");
const fs = require("fs");
const path = require("path");
const { execSync } = require("child_process");

async function captureAudioFromSongPage(songUrl, outputMp3Path) {
  let browser;
  try {
    browser = await puppeteer.connect({ browserURL: "http://127.0.0.1:9222", defaultViewport: null });
  } catch (e) {
    const portPath = path.join(process.env.HOME, ".config/google-chrome/DevToolsActivePort");
    const [port, rawPath] = fs.readFileSync(portPath, "utf8").trim().split("\n");
    browser = await puppeteer.connect({ browserWSEndpoint: `ws://127.0.0.1:${port}${rawPath}`, defaultViewport: null });
  }

  const tab = await browser.newPage();
  try {
    console.log(`\n--- Capturing Audio from ${songUrl} ---`);
    
    // Install hook before ANY script or network request starts
    await tab.evaluateOnNewDocument(() => {
      window._capturedAudioChunks = [];
      const origAppend = SourceBuffer.prototype.appendBuffer;
      SourceBuffer.prototype.appendBuffer = function(data) {
        const u8 = new Uint8Array(data.buffer ? data.buffer.slice(data.byteOffset, data.byteOffset + data.byteLength) : data.slice(0));
        window._capturedAudioChunks.push(u8);
        return origAppend.apply(this, arguments);
      };
    });

    await tab.goto(songUrl, { waitUntil: "domcontentloaded", timeout: 30000 });
    
    // Wait for the song to finish preparing and Play button to be enabled (up to 60s)
    console.log("Waiting for song playback to be ready...");
    await tab.waitForFunction(() => {
      const btn = document.querySelector("button[aria-label=\"Play\"]");
      return btn && !btn.disabled && !document.body.innerText.includes("Preparing song for playback");
    }, { timeout: 60000 });
    
    await new Promise(r => setTimeout(r, 1500));

    // Trigger playback
    console.log("Triggering playback...");
    await tab.click("button[aria-label=\"Play\"]");
    await new Promise(r => setTimeout(r, 2000));

    // Fast-buffer track at 16x speed
    console.log("Buffering audio at 16x speed...");
    await tab.evaluate(async () => {
      let audio = null;
      for (let w = 0; w < 30; w++) {
        audio = Array.from(document.querySelectorAll("audio")).find(a => (a.src && a.src.startsWith("blob:")) || (a.duration > 1 && !a.src.includes("sil-100")));
        if (audio && (audio.duration > 1 || audio.src.startsWith("blob:"))) break;
        await new Promise(r => setTimeout(r, 500));
      }
      if (!audio) return;
      audio.muted = true;
      if (audio.paused) {
        await audio.play().catch(() => {});
      }
      audio.playbackRate = 16;
      await new Promise(resolve => {
        audio.onended = resolve;
        setTimeout(resolve, 15000); // 15s at 16x is 240s of audio
      });
      audio.pause();
    });

    await new Promise(r => setTimeout(r, 1000));

    // Extract chunks
    const captureResult = await tab.evaluate(() => {
      if (!window._capturedAudioChunks || window._capturedAudioChunks.length === 0) {
        return { error: "No chunks captured" };
      }
      const blob = new Blob(window._capturedAudioChunks, { type: "audio/mp4" });
      return new Promise(resolve => {
        const reader = new FileReader();
        reader.onloadend = () => resolve({
          chunks: window._capturedAudioChunks.length,
          totalBytes: window._capturedAudioChunks.reduce((a, b) => a + b.length, 0),
          b64: reader.result.split(",")[1]
        });
        reader.readAsDataURL(blob);
      });
    });

    if (captureResult.error || !captureResult.b64) {
      throw new Error(`Capture failed: ${captureResult.error || "empty b64"}`);
    }

    console.log(`Captured ${captureResult.chunks} chunks (${(captureResult.totalBytes / 1024 / 1024).toFixed(2)} MB)`);
    const tempM4a = outputMp3Path.replace(/\.mp3$/, ".m4a");
    const buffer = Buffer.from(captureResult.b64, "base64");
    fs.writeFileSync(tempM4a, buffer);

    console.log(`Converting ${tempM4a} -> ${outputMp3Path}...`);
    execSync(`ffmpeg -y -i "${tempM4a}" -c:a libmp3lame -q:a 2 "${outputMp3Path}"`, { stdio: "inherit" });

    const probe = execSync(`ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "${outputMp3Path}"`, { encoding: "utf8" }).trim();
    const duration = parseFloat(probe);
    console.log(`✅ Final MP3 Duration: ${duration.toFixed(1)}s (Saved to ${outputMp3Path})`);
    return { success: true, duration, path: outputMp3Path };
  } finally {
    await tab.close().catch(() => {});
    await browser.disconnect();
  }
}

if (require.main === module) {
  const url = process.argv[2];
  const out = process.argv[3];
  if (!url || !out) {
    console.error("Usage: node capture_suno_song.js <song_url> <output_mp3>");
    process.exit(1);
  }
  captureAudioFromSongPage(url, out).catch(err => {
    console.error("Capture error:", err);
    process.exit(1);
  });
}

module.exports = { captureAudioFromSongPage };
