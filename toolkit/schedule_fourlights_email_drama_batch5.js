const puppeteer = require('puppeteer-core');
const fs = require('fs');
const { uploadAndSchedule } = require('./schedule_fourlights_texts_batch2');

const QUEUE = JSON.parse(fs.readFileSync('/home/jeremy/PhoneShare/email_drama_batch5/email_drama_batch5_schedule.json', 'utf8')).map(item => ({
  id: item.id,
  file: item.file_path,
  title: item.title,
  day: String(item.day).padStart(2, '0'),
  hour: String(item.hour),
  min: String(item.min),
  caption: item.tiktok_caption
}));

module.exports = { QUEUE };
