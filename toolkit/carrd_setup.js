const { evalJs } = require('/home/jeremy/.gemini/antigravity/scratch/cdp_helper.js');

const buttonsData = [
    { label: '💰 Claim $20–$100 Freecash Welcome Bonus', url: 'https://freecash.com/r/Tiktokplays' },
    { label: '🎧 Watch Original Stories on TikTok', url: 'https://www.tiktok.com/@tiktokplaygames' },
    { label: '📺 Watch Compilations on YouTube', url: 'https://www.youtube.com/@TiktokPlaysGames' },
    { label: '🎙️ Shure SM7B Vocal Microphone', url: 'https://www.amazon.com/dp/B0002E4Z8M?tag=tiktokplays-20' },
    { label: '🎧 Sony WH-1000XM5 ANC Headphones', url: 'https://www.amazon.com/dp/B09XS7JWHH?tag=tiktokplays-20' },
    { label: '🎛️ Elgato Stream Deck MK.2', url: 'https://www.amazon.com/dp/B09738CV2G?tag=tiktokplays-20' },
    { label: '⌨️ SteelSeries Apex Pro Keyboard', url: 'https://www.amazon.com/dp/B0B7F8335Q?tag=tiktokplays-20' },
    { label: '✉️ Business & Sponsor Inquiries', url: 'mailto:business@tiktokplays.com' }
];

async function run() {
    const tabId = 'C79897D5EBAE49BCC3C0F3DAEA8BF833';

    // 1. Ensure properties panel for buttons01 is open
    let isOpen = await evalJs(tabId, `
        (() => {
            const p = document.querySelector('#properties-panel');
            return p && window.getComputedStyle(p).display !== 'none';
        })()
    `);

    if (!isOpen) {
        console.log('Opening properties panel for buttons01...');
        await evalJs(tabId, `
            (() => {
                const b = document.querySelector('.--buttons-component') || document.querySelector('[class*="--instance-buttons"]');
                if (b) {
                    const rect = b.getBoundingClientRect();
                    const x = rect.left + rect.width / 2;
                    const y = rect.top + rect.height / 2;
                    ['pointerdown', 'mousedown', 'pointerup', 'mouseup', 'click'].forEach(t => {
                        b.dispatchEvent(new MouseEvent(t, { bubbles: true, cancelable: true, clientX: x, clientY: y }));
                    });
                }
            })()
        `);
        await new Promise(r => setTimeout(r, 600));
    }

    // 2. Add buttons until we have 8
    let count = await evalJs(tabId, `document.querySelectorAll('#properties-panel input[name^="label_"]').length`);
    console.log('Current button input count:', count);

    while (count < buttonsData.length) {
        console.log(`Adding button ${count + 1}/${buttonsData.length}...`);
        await evalJs(tabId, `
            (() => {
                const addBtn = document.querySelector('#properties-panel .button.do-add');
                if (addBtn) addBtn.click();
            })()
        `);
        await new Promise(r => setTimeout(r, 500));
        count = await evalJs(tabId, `document.querySelectorAll('#properties-panel input[name^="label_"]').length`);
    }
    console.log('All 8 button inputs present!');

    // 3. Fill values
    const fillResult = await evalJs(tabId, `
        (() => {
            const data = ${JSON.stringify(buttonsData)};
            const labelInputs = Array.from(document.querySelectorAll('#properties-panel input[name^="label_"]'));
            const urlInputs = Array.from(document.querySelectorAll('#properties-panel input[name^="url_"]'));

            data.forEach((item, idx) => {
                if (labelInputs[idx]) {
                    labelInputs[idx].value = item.label;
                    labelInputs[idx].dispatchEvent(new Event('input', { bubbles: true }));
                    labelInputs[idx].dispatchEvent(new Event('change', { bubbles: true }));
                }
                if (urlInputs[idx]) {
                    urlInputs[idx].value = item.url;
                    urlInputs[idx].dispatchEvent(new Event('input', { bubbles: true }));
                    urlInputs[idx].dispatchEvent(new Event('change', { bubbles: true }));
                }
            });

            const doneBtn = Array.from(document.querySelectorAll('#properties-panel .button')).find(b => b.innerText.trim() === 'Done');
            if (doneBtn) {
                doneBtn.click();
                return 'Filled buttons and clicked Done';
            }
            return 'Filled buttons, no Done button found';
        })()
    `);
    console.log('Fill result:', fillResult);
    await new Promise(r => setTimeout(r, 1000));

    // 4. Check canvas buttons
    const canvasButtons = await evalJs(tabId, `
        (() => {
            const btnEl = document.querySelector('.--buttons-component');
            if (!btnEl) return 'no buttons component';
            return Array.from(btnEl.querySelectorAll('a, li, .button, span'))
                .map(e => e.innerText?.trim())
                .filter(Boolean);
        })()
    `);
    console.log('Canvas buttons verified:', canvasButtons);

    // 5. Open publish panel and publish!
    console.log('Opening publish panel...');
    const pubOpen = await evalJs(tabId, `
        (() => {
            const pub = document.querySelector('#menu [data-action="publish"]');
            if (!pub) return 'no publish in menu';
            const rect = pub.getBoundingClientRect();
            const x = rect.left + rect.width / 2;
            const y = rect.top + rect.height / 2;
            ['pointerdown', 'mousedown', 'pointerup', 'mouseup', 'click'].forEach(t => {
                pub.dispatchEvent(new MouseEvent(t, { bubbles: true, cancelable: true, clientX: x, clientY: y }));
            });
            return 'clicked publish menu item';
        })()
    `);
    console.log('Publish menu click:', pubOpen);
    await new Promise(r => setTimeout(r, 1000));

    // In publish panel, click "Publish Changes"
    const doPublish = await evalJs(tabId, `
        (() => {
            const p = document.querySelector('#publish-panel');
            if (!p) return 'no publish panel';
            // Find publish button
            const allBtns = Array.from(p.querySelectorAll('button, .button, input[type="submit"]'));
            const pubBtn = allBtns.find(b => {
                const t = (b.innerText || b.value || '').trim();
                return t === 'Publish Changes' || t === 'Publish';
            });
            if (pubBtn) {
                pubBtn.click();
                return 'Clicked ' + (pubBtn.innerText || pubBtn.value);
            }
            return 'Publish button not found among: ' + allBtns.map(b => b.innerText || b.value).join(', ');
        })()
    `);
    console.log('Publish action:', doPublish);
}

run().catch(err => {
    console.error('Error running setup:', err);
    process.exit(1);
});
