#!/usr/bin/env node
/**
 * schedule_all_batch02.js
 * Automatically schedules Batch 02 Texts After Dark photo carousels to @fourlights_main on TikTok Studio.
 */

const { execSync } = require("child_process");
const path = require("path");
const fs = require("fs");

const BATCH_FILE = path.join(__dirname, "../stories/texts_after_dark/batch_02.json");
const SCHEDULE_SCRIPT = path.join(__dirname, "schedule_photo_carousel.js");

const DATES = [
  { id: "texts_07_roommate_crypto_power_split", date: "2026-11-15", time: "17:00" },
  { id: "texts_08_hoa_lawn_caliper_fine", date: "2026-11-16", time: "17:00" },
  { id: "texts_09_friend_wedding_photo_demands", date: "2026-11-17", time: "17:00" },
  { id: "texts_10_babysitter_fridge_pantry_dock", date: "2026-11-18", time: "17:00" },
  { id: "texts_11_wedding_cake_cutting_ambush", date: "2026-11-19", time: "17:00" },
  { id: "texts_12_boss_vacation_laptop_emergency", date: "2026-11-20", time: "17:00" },
  { id: "texts_13_first_class_luggage_squatter", date: "2026-11-21", time: "17:00" }
];

async function main() {
  console.log("=======================================================");
  console.log("🚀 BATCH 02 AUTOMATED CAROUSEL SCHEDULER (@fourlights_main)");
  console.log(`📅 Stories to schedule: ${DATES.length}`);
  console.log("=======================================================");

  for (let i = 0; i < DATES.length; i++) {
    const item = DATES[i];
    console.log(`\n[${i + 1}/${DATES.length}] Scheduling ${item.id} for ${item.date} at ${item.time}...`);
    try {
      execSync(`node "${SCHEDULE_SCRIPT}" --story-id "${item.id}" --date "${item.date}" --time "${item.time}"`, {
        stdio: "inherit"
      });
      console.log(`✅ Successfully scheduled ${item.id}`);
    } catch (err) {
      console.error(`⚠️ Failed to schedule ${item.id}:`, err.message);
      // If TikTok date limit hit (e.g. 10 days out), log clearly
      if (err.message.includes("not found or disabled in DatePicker")) {
        console.warn(`🛑 Date limit reached at ${item.date}. Remaining stories can be scheduled when date rolls forward.`);
        break;
      }
    }
  }
}

main().catch(console.error);
