import asyncio
import json
import urllib.request
from pathlib import Path
import websockets
import sys

sys.path.insert(0, '/home/jeremy/Documents/antigravity/keen-rutherford/toolkit')
from batch_render_and_draft_hooks import MAG_HOOKS, KNIFE_HOOKS

DRAFTS_DIR = Path("/home/jeremy/PhoneShare/drafts")

target_ids = ['mag_hook_09_tt_made_buy', 'knife_hook_02_tomato_test']
targets = [h for h in (MAG_HOOKS + KNIFE_HOOKS) if h['id'] in target_ids]

async def cdp_call(ws, method, params=None, msg_id=1):
    payload = {'id': msg_id, 'method': method}
    if params:
        payload['params'] = params
    await ws.send(json.dumps(payload))
    while True:
        msg = json.loads(await ws.recv())
        if msg.get('id') == msg_id:
            return msg

async def upload_target(ws, item):
    video_path = DRAFTS_DIR / f"{item['id']}.mp4"
    print(f"\n==========================================")
    print(f"Uploading: {item['id']}")
    print(f"==========================================")

    # 1. Navigate
    await cdp_call(ws, 'Page.navigate', {'url': 'https://www.tiktok.com/tiktokstudio/upload?from=upload'}, msg_id=10)
    
    # 2. Wait for dropzone
    for p in range(25):
        await asyncio.sleep(1.0)
        # Discard any previous unsaved modal
        expr_discard = '(() => { const d = Array.from(document.querySelectorAll("button")).find(b => b.innerText.trim() === "Discard"); if (d) { d.click(); return "Discarded"; } return "None"; })()'
        await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_discard}, msg_id=20 + p)
        
        expr_dropzone = '(() => !!document.querySelector("input[type=file]") && document.body.innerText.includes("Select videos"))()'
        r = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_dropzone, 'returnByValue': True}, msg_id=50 + p)
        if r['result']['result']['value']:
            print(f"Dropzone ready at poll {p}")
            break

    # 3. Set file
    await cdp_call(ws, 'DOM.enable', msg_id=100)
    doc = await cdp_call(ws, 'DOM.getDocument', msg_id=101)
    q = await cdp_call(ws, 'DOM.querySelector', {'nodeId': doc['result']['root']['nodeId'], 'selector': 'input[type=\"file\"]'}, msg_id=102)
    await cdp_call(ws, 'DOM.setFileInputFiles', {'nodeId': q['result']['nodeId'], 'files': [str(video_path)]}, msg_id=103)
    print(f"Attached: {video_path.name}")

    # 4. Wait for upload to reach 100%
    for p in range(45):
        await asyncio.sleep(1.5)
        check = '''
        (() => {
            const text = document.body.innerText;
            const isUploaded = text.includes('Uploaded') || text.includes('Upload complete') || text.includes('100%');
            const btns = Array.from(document.querySelectorAll('button'));
            const draftBtn = btns.find(b => b.innerText.trim() === 'Save draft');
            const hasEditor = !!document.querySelector('.public-DraftEditor-content');
            return { isUploaded, hasDraftBtn: !!draftBtn, draftDisabled: draftBtn ? draftBtn.disabled : true, hasEditor };
        })()
        '''
        res = await cdp_call(ws, 'Runtime.evaluate', {'expression': check, 'returnByValue': True}, msg_id=200 + p)
        v = res['result']['result']['value']
        if v['isUploaded'] and v['hasDraftBtn'] and not v['draftDisabled'] and v['hasEditor']:
            print(f"Uploaded and form ready at poll {p}")
            break

    # 5. Caption
    caption = item['caption']
    print(f"Setting caption: {caption[:40]}...")
    expr_cap = f'''
    (() => {{
        const editor = document.querySelector('.public-DraftEditor-content');
        if (!editor) return 'No editor';
        editor.focus();
        document.execCommand('selectAll', false, null);
        document.execCommand('delete', false, null);
        document.execCommand('insertText', false, {json.dumps(caption)});
        editor.dispatchEvent(new Event('input', {{ bubbles: true }}));
        return 'Caption set';
    }})()
    '''
    await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_cap}, msg_id=300)
    await asyncio.sleep(1.0)

    # 6. Click Save draft
    print("Clicking 'Save draft'...")
    expr_save = '(() => { const b = Array.from(document.querySelectorAll("button")).find(btn => btn.innerText.trim() === "Save draft"); if (b && !b.disabled) { b.click(); return "Clicked"; } return "Failed"; })()'
    await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_save}, msg_id=400)

    # 7. Check for modal (copyright check still running) or redirect
    print("Waiting for modal or redirect...")
    for p in range(25):
        await asyncio.sleep(1.0)
        # Check if 'Save anyway' button appeared
        expr_anyway = '''
        (() => {
            const btns = Array.from(document.querySelectorAll('button'));
            const b = btns.find(btn => btn.innerText.trim() === 'Save anyway');
            if (b) {
                b.click();
                return 'Clicked Save anyway';
            }
            return 'None';
        })()
        '''
        r_anyway = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_anyway, 'returnByValue': True}, msg_id=450 + p)
        if r_anyway['result']['result']['value'] == 'Clicked Save anyway':
            print("Modal detected: Clicked 'Save anyway'!")

        # Check redirect
        expr_url = '(() => window.location.href)()'
        u = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_url, 'returnByValue': True}, msg_id=500 + p)
        if '/tiktokstudio/content' in u['result']['result']['value']:
            print(f"SUCCESS: Saved draft for {item['id']}!")
            break

    await asyncio.sleep(2.0)

async def main():
    tabs = json.loads(urllib.request.urlopen('http://localhost:9222/json').read().decode())
    tt_tab = next(t for t in tabs if 'tiktok.com' in t.get('url', '') and t.get('type') == 'page')
    print(f"Connecting to tab: {tt_tab['id']}")

    async with websockets.connect(tt_tab['webSocketDebuggerUrl'], max_size=25*1024*1024) as ws:
        for item in targets:
            await upload_target(ws, item)

    print("\n==========================================")
    print("FINISHED REMAINING 2 DRAFTS!")
    print("==========================================")

if __name__ == '__main__':
    asyncio.run(main())
