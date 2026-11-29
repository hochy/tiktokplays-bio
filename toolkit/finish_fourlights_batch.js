#!/usr/bin/env node
/**
 * Master Autopilot Finisher for FourLights Batch Videos
 * Automatically checks for pending/unscheduled songs in the active batch,
 * generates and captures audio from Suno when credits reset,
 * renders the 1080x1920 video with whisper sync, and schedules to @fourlights_main on TikTok Studio.
 */

const fs = require("fs");
const path = require("path");
const { execSync } = require("child_process");

const ROOT_DIR = path.resolve(__dirname, "..");
const SCHEDULE_FILE = path.join(ROOT_DIR, "stories/text_songs/songs_batch4_schedule.json");
const LOG_FILE = "/home/jeremy/PhoneShare/fourlights_finish_cron.log";

function log(msg) {
  const ts = new Date().toISOString();
  const line = `[${ts}] ${msg}`;
  console.log(line);
  try {
    fs.appendFileSync(LOG_FILE, line + "\n", "utf8");
  } catch (e) {}
}

async function ensureChrome() {
  try {
    const res = await fetch("http://127.0.0.1:9222/json/version");
    if (res.ok) {
      log("Chrome remote debugging verified on port 9222.");
      return;
    }
  } catch (e) {}

  log("Starting Chrome remote debugging instance...");
  execSync(
    'DISPLAY=:0 /opt/google/chrome/chrome --remote-debugging-port=9222 --remote-allow-origins="*" --user-data-dir=/home/jeremy/.config/google-chrome-remote --restore-last-session >/dev/null 2>&1 &',
    { stdio: "ignore" }
  );
  // Wait up to 10s
  for (let i = 0; i < 10; i++) {
    await new Promise(r => setTimeout(r, 1000));
    try {
      const res = await fetch("http://127.0.0.1:9222/json/version");
      if (res.ok) {
        log("Chrome successfully started and listening on 9222.");
        return;
      }
    } catch (e) {}
  }
  throw new Error("Failed to start Chrome on port 9222");
}

async function run() {
  log("===============================================================");
  log("🚀 Starting FourLights Finish Autopilot Job");
  log("===============================================================");

  if (!fs.existsSync(SCHEDULE_FILE)) {
    log(`Schedule file not found: ${SCHEDULE_FILE}`);
    process.exit(1);
  }

  const schedule = JSON.parse(fs.readFileSync(SCHEDULE_FILE, "utf8"));
  log(`Loaded ${schedule.length} stories from schedule file.`);

  // Check active batches in order: batch 4, then batch 5, then batch 6, then batch 7
  const batchFiles = [
    { schedule: "stories/text_songs/songs_batch4_schedule.json", genScript: "toolkit/generate_batch4_suno.js" },
    { schedule: "stories/text_songs/songs_batch5_schedule.json", genScript: "toolkit/generate_batch5_suno.js" },
    { schedule: "stories/text_songs/songs_batch6_schedule.json", genScript: "toolkit/generate_batch6_suno.js" },
    { schedule: "stories/text_songs/songs_batch7_schedule.json", genScript: "toolkit/generate_batch7_suno.js" }
  ];

  const MAX_DAILY_STORIES = 2; // Stagger Suno generation to 2 songs/day for natural creator cadence & credit pacing

  for (const batch of batchFiles) {
    const fullPath = path.join(ROOT_DIR, batch.schedule);
    if (!fs.existsSync(fullPath)) continue;

    const schedule = JSON.parse(fs.readFileSync(fullPath, "utf8"));
    const unrendered = schedule.filter(item => !fs.existsSync(item.file_path));

    if (unrendered.length > 0) {
      const toProcess = unrendered.slice(0, MAX_DAILY_STORIES);
      const nums = toProcess.map(item => parseInt(item.id.replace("story_", ""), 10));
      const minNum = Math.min(...nums);
      const maxNum = Math.max(...nums);

      log(`Checking ${batch.schedule}: ${unrendered.length}/${schedule.length} pending stories.`);
      log(`Staggering Suno generation: processing next ${toProcess.length} stories (Stories ${minNum} to ${maxNum}) for today's run...`);
      await ensureChrome();

      try {
        execSync(`node ${batch.genScript} ${minNum} ${maxNum}`, {
          cwd: ROOT_DIR,
          stdio: "inherit"
        });
      } catch (err) {
        log(`Generation error: ${err.message}`);
      }

      const freshlyRendered = toProcess.filter(item => fs.existsSync(item.file_path));
      if (freshlyRendered.length > 0) {
        await ensureChrome();
        const startId = freshlyRendered[0].id;
        const endId = freshlyRendered[freshlyRendered.length - 1].id;
        log(`Scheduling freshly rendered videos (${startId} to ${endId}) to @fourlights_main...`);
        try {
          execSync(`node toolkit/schedule_fourlights_songs.js ${batch.schedule} ${startId} ${endId}`, {
            cwd: ROOT_DIR,
            stdio: "inherit"
          });
          log(`✅ Successfully scheduled ${freshlyRendered.length} videos!`);
        } catch (err) {
          log(`Scheduling error: ${err.message}`);
        }
      } else {
        log("⚠️ No new videos were rendered (likely waiting for Suno daily credit reset at 12:00 PM CST).");
      }
      break; // Only process one active batch per cron run
    } else {
      log(`🎉 All videos in ${batch.schedule} are already rendered!`);
    }
  }

  log("Autopilot run complete.\n");
}

run().catch(err => {
  log(`FATAL ERROR: ${err.stack || err.message}`);
  process.exit(1);
});
