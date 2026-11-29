import asyncio
import json
import urllib.request
import websockets
import sys

sys.path.insert(0, '/home/jeremy/Documents/antigravity/keen-rutherford/toolkit')
from batch_render_and_draft_hooks import ALL_HOOKS

# Map hook ID to caption
CAPTIONS = {h['id']: h['caption'] for h in ALL_HOOKS}

async def cdp_call(ws, method, params=None, msg_id=1):
    payload = {'id': msg_id, 'method': method}
    if params:
        payload['params'] = params
    await ws.send(json.dumps(payload))
    while True:
        msg = json.loads(await ws.recv())
        if msg.get('id') == msg_id:
            return msg

async def update_all_drafts():
    tabs = json.loads(urllib.request.urlopen('http://localhost:9222/json').read().decode())
    tt_tab = next(t for t in tabs if 'tiktok.com' in t.get('url', '') and t.get('type') == 'page')
    print(f"Connecting to tab: {tt_tab['id']}")

    async with websockets.connect(tt_tab['webSocketDebuggerUrl'], max_size=25*1024*1024) as ws:
        # 1. Ensure we are on drafts page
        await cdp_call(ws, 'Page.navigate', {'url': 'https://www.tiktok.com/tiktokstudio/content?tab=draft'}, msg_id=1)
        await asyncio.sleep(4)

        updated_count = 0
        while True:
            # Wait for table rows to be loaded
            for _ in range(15):
                r_rows = await cdp_call(ws, 'Runtime.evaluate', {
                    'expression': '(() => document.querySelectorAll("[data-tt=\\"components_DraftRowLayout_FlexRow\\"]").length)()',
                    'returnByValue': True
                }, msg_id=5)
                if r_rows['result']['result']['value'] > 1:
                    break
                await asyncio.sleep(1.0)

            # Find the first draft row that still has a filename
            find_expr = r'''
            (() => {
                const rows = Array.from(document.querySelectorAll('[data-tt="components_DraftRowLayout_FlexRow"]')).slice(1);
                for (let i = 0; i < rows.length; i++) {
                    const row = rows[i];
                    const text = row.innerText;
                    const match = text.match(/(mag_hook_\d+_[a-z0-9_]+|knife_hook_\d+_[a-z0-9_]+)/);
                    if (match) {
                        const penBtn = row.querySelector('button');
                        if (penBtn) {
                            return { found: true, hookId: match[1], index: i };
                        }
                    }
                }
                return { found: false, totalRows: rows.length };
            })()
            '''
            r = await cdp_call(ws, 'Runtime.evaluate', {'expression': find_expr, 'returnByValue': True}, msg_id=10)
            res = r['result']['result']['value']
            if not res['found']:
                print(f"\nAll drafts have been updated with full descriptions! (Total updated: {updated_count})")
                break

            hook_id = res['hookId']
            idx = res['index']
            caption = CAPTIONS.get(hook_id)
            if not caption:
                print(f"Warning: No caption found for {hook_id}")
                break

            updated_count += 1
            print(f"\n==========================================")
            print(f"[{updated_count}] Updating Draft: {hook_id}")
            print(f"Caption: {caption[:60]}...")
            print(f"==========================================")

            # Click pen button for this row
            click_pen_expr = f'''
            (() => {{
                const rows = Array.from(document.querySelectorAll('[data-tt="components_DraftRowLayout_FlexRow"]')).slice(1);
                const row = rows[{idx}];
                if (!row) return 'Row not found';
                const pen = row.querySelector('button');
                if (pen) {{
                    pen.click();
                    return 'Clicked';
                }}
                return 'Pen not found';
            }})()
            '''
            await cdp_call(ws, 'Runtime.evaluate', {'expression': click_pen_expr}, msg_id=20)

            # Wait for editor to load
            for poll in range(25):
                await asyncio.sleep(1.0)
                check_ed = '(() => !!document.querySelector(".public-DraftEditor-content"))()'
                c = await cdp_call(ws, 'Runtime.evaluate', {'expression': check_ed, 'returnByValue': True}, msg_id=30 + poll)
                if c['result']['result']['value']:
                    break
            else:
                print("Error: Editor did not load in time")
                continue

            await asyncio.sleep(0.5)

            # Focus and select all
            expr_focus = '''
            (() => {
                const editor = document.querySelector('.public-DraftEditor-content');
                if (!editor) return false;
                editor.focus();
                document.execCommand('selectAll', false, null);
                return true;
            })()
            '''
            await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_focus}, msg_id=60)
            await asyncio.sleep(0.3)

            # Insert new caption via CDP Input.insertText
            await cdp_call(ws, 'Input.insertText', {'text': caption}, msg_id=61)
            await asyncio.sleep(0.8)

            # Click Save draft
            expr_save = '''
            (() => {
                const btns = Array.from(document.querySelectorAll('button'));
                const b = btns.find(btn => btn.innerText.trim() === 'Save draft');
                if (b && !b.disabled) {
                    b.click();
                    return 'Clicked';
                }
                return 'Not clickable';
            })()
            '''
            await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_save}, msg_id=70)

            # Wait for modal or redirect back to drafts
            for poll in range(25):
                await asyncio.sleep(1.0)
                # Check for 'Save anyway' modal
                expr_anyway = '''
                (() => {
                    const btns = Array.from(document.querySelectorAll('button'));
                    const anyway = btns.find(b => b.innerText.trim() === 'Save anyway');
                    if (anyway) {
                        anyway.click();
                        return 'Clicked Save anyway';
                    }
                    return window.location.href;
                })()
                '''
                r_modal = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_anyway, 'returnByValue': True}, msg_id=80 + poll)
                val = r_modal['result']['result']['value']
                if val == 'Clicked Save anyway':
                    print("Dismissed modal ('Save anyway')")
                elif '/tiktokstudio/content?tab=draft' in val:
                    print(f"SUCCESS: Updated description for {hook_id}!")
                    break

            await asyncio.sleep(3.0)

asyncio.run(update_all_drafts())
