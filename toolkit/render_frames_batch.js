const puppeteer = require('puppeteer-core');
const fs = require('fs');

async function main() {
    const jsonPath = process.argv[2];
    if (!jsonPath || !fs.existsSync(jsonPath)) {
        console.error('Usage: node render_frames_batch.js <tasks.json>');
        process.exit(1);
    }

    const tasks = JSON.parse(fs.readFileSync(jsonPath, 'utf8'));
    console.log(`Starting batch render of ${tasks.length} frames...`);

    const browser = await puppeteer.launch({
        executablePath: '/usr/bin/google-chrome',
        headless: 'new',
        args: [
            '--no-sandbox',
            '--disable-gpu',
            '--disable-dev-shm-usage',
            '--hide-scrollbars'
        ]
    });

    const page = await browser.newPage();
    await page.setViewport({ width: 1080, height: 1920, deviceScaleFactor: 1 });

    for (let i = 0; i < tasks.length; i++) {
        const { html, out_png } = tasks[i];
        await page.setContent(html, { waitUntil: 'load' });
        await page.screenshot({ path: out_png, type: 'png' });
        if ((i + 1) % 5 === 0 || i === tasks.length - 1) {
            console.log(`  Rendered frame ${i + 1}/${tasks.length}`);
        }
    }

    await browser.close();
    console.log('Batch render complete!');
}

main().catch(err => {
    console.error('Batch render error:', err);
    process.exit(1);
});
