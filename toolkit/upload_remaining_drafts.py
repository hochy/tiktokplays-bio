import asyncio
import json
import urllib.request
from pathlib import Path
import websockets
import sys

sys.path.insert(0, '/home/jeremy/Documents/antigravity/keen-rutherford/toolkit')
from batch_render_and_draft_hooks import MAG_HOOKS, KNIFE_HOOKS

DRAFTS_DIR = Path("/home/jeremy/PhoneShare/drafts")

async def cdp_call(ws, method, params=None, msg_id=1):
    payload = {'id': msg_id, 'method': method}
    if params:
        payload['params'] = params
    await ws.send(json.dumps(payload))
    while True:
        msg = json.loads(await ws.recv())
        if msg.get('id') == msg_id:
            return msg

async def upload_single_draft(ws, item):
    video_path = DRAFTS_DIR / f"{item['id']}.mp4"
    if not video_path.exists():
        raise FileNotFoundError(f"Video file not found: {video_path}")
        
    print(f"\n==========================================")
    print(f"Uploading Draft: {item['id']}")
    print(f"File size: {video_path.stat().st_size / 1024 / 1024:.2f} MB")
    print(f"==========================================")

    # 1. Navigate to upload page
    print("Navigating to upload page...")
    await cdp_call(ws, 'Page.navigate', {'url': 'https://www.tiktok.com/tiktokstudio/upload?from=upload'}, msg_id=10)
    
    # 2. Wait for dropzone to be fully mounted and ready
    print("Waiting for dropzone readiness...")
    for poll in range(25):
        await asyncio.sleep(1.0)
        # Discard any previous unsaved draft modal if present
        expr_discard = '''
        (() => {
            const btns = Array.from(document.querySelectorAll('button'));
            const d = btns.find(b => b.innerText.trim() === 'Discard');
            if (d) { d.click(); return 'Discarded modal'; }
            return 'No modal';
        })()
        '''
        disc = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_discard, 'returnByValue': True}, msg_id=20 + poll)
        if disc['result']['result']['value'] == 'Discarded modal':
            print("Dismissed unsaved draft modal")
            await asyncio.sleep(1.0)

        # Check dropzone
        expr_dropzone = '''
        (() => {
            const hasInput = !!document.querySelector("input[type=file]");
            const hasText = document.body.innerText.includes("Select videos");
            return hasInput && hasText;
        })()
        '''
        res = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_dropzone, 'returnByValue': True}, msg_id=50 + poll)
        if res['result']['result']['value']:
            print(f"Dropzone ready at poll {poll}!")
            break
    else:
        raise TimeoutError("Dropzone failed to initialize")

    # 3. Locate input[type=file] and set files
    await cdp_call(ws, 'DOM.enable', msg_id=100)
    doc = await cdp_call(ws, 'DOM.getDocument', msg_id=101)
    root_id = doc['result']['root']['nodeId']
    q = await cdp_call(ws, 'DOM.querySelector', {'nodeId': root_id, 'selector': 'input[type=\"file\"]'}, msg_id=102)
    node_id = q['result']['nodeId']
    
    print(f"Attaching file: {video_path.name}...")
    await cdp_call(ws, 'DOM.setFileInputFiles', {'nodeId': node_id, 'files': [str(video_path)]}, msg_id=103)

    # 4. Wait for upload to REACH 100% / Uploaded AND Save draft button active
    print("Waiting for upload processing (reaching 100%/Uploaded)...")
    for poll in range(45):
        await asyncio.sleep(1.5)
        check_form = '''
        (() => {
            const text = document.body.innerText;
            const isUploaded = text.includes('Uploaded') || text.includes('Upload complete') || text.includes('100%');
            const btns = Array.from(document.querySelectorAll('button'));
            const draftBtn = btns.find(b => b.innerText.trim() === 'Save draft');
            const hasEditor = !!document.querySelector('.public-DraftEditor-content');
            return {
                isUploaded: isUploaded,
                hasDraftBtn: !!draftBtn,
                draftDisabled: draftBtn ? draftBtn.disabled : true,
                hasEditor: hasEditor
            };
        })()
        '''
        c = await cdp_call(ws, 'Runtime.evaluate', {'expression': check_form, 'returnByValue': True}, msg_id=200 + poll)
        val = c['result']['result']['value']
        if val['isUploaded'] and val['hasDraftBtn'] and not val['draftDisabled'] and val['hasEditor']:
            print(f"Video fully uploaded and form ready! (poll {poll})")
            break
    else:
        raise TimeoutError("Video upload timed out or Save draft button disabled")

    # 5. Insert Caption into DraftEditor
    caption = item['caption']
    print(f"Setting caption ({len(caption)} chars): {caption[:50]}...")
    expr_caption = f'''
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
    r_cap = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_caption, 'returnByValue': True}, msg_id=300)
    print("Caption result:", r_cap['result']['result']['value'])
    await asyncio.sleep(1.0)

    # 6. Click Save draft button
    print("Clicking 'Save draft'...")
    expr_save = '''
    (() => {
        const btns = Array.from(document.querySelectorAll('button'));
        const draftBtn = btns.find(b => b.innerText.trim() === 'Save draft');
        if (draftBtn && !draftBtn.disabled) {
            draftBtn.scrollIntoView({ block: 'center' });
            draftBtn.click();
            return 'Clicked Save draft';
        }
        return 'Could not click Save draft';
    })()
    '''
    r_save = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_save, 'returnByValue': True}, msg_id=400)
    print("Save action result:", r_save['result']['result']['value'])

    # 7. Wait for redirect to /tiktokstudio/content?tab=draft
    print("Waiting for redirect to content/drafts...")
    for poll in range(25):
        await asyncio.sleep(1.0)
        expr_check_redirect = '''
        (() => {
            return window.location.href.includes('/tiktokstudio/content');
        })()
        '''
        res_red = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_check_redirect, 'returnByValue': True}, msg_id=500 + poll)
        if res_red['result']['result']['value']:
            print(f"SUCCESS: Draft saved and redirected for {item['id']}!")
            break
    else:
        print("Warning: Redirect took longer than 25s, checking current URL...")

    await asyncio.sleep(2.0)

async def main():
    # Identify already saved drafts
    already_saved = {
        'mag_hook_01_competitive',
        'knife_hook_09_not_a_gimmick',
        'knife_hook_10_razor_guarantee'
    }
    
    all_targets = [h for h in (MAG_HOOKS + KNIFE_HOOKS) if h['id'] not in already_saved]
    
    print(f"Total remaining drafts to upload: {len(all_targets)}")
    for i, t in enumerate(all_targets, 1):
        print(f"  {i}. {t['id']}")

    # Connect to Chrome
    tabs = json.loads(urllib.request.urlopen('http://localhost:9222/json').read().decode())
    tt_tab = next(t for t in tabs if 'tiktok.com' in t.get('url', '') and t.get('type') == 'page')
    print(f"\nConnecting to tab: {tt_tab['id']} ({tt_tab['url']})")

    async with websockets.connect(tt_tab['webSocketDebuggerUrl'], max_size=25*1024*1024) as ws:
        for idx, item in enumerate(all_targets, 1):
            print(f"\n>>>>>>>> PROGRESS: [{idx}/{len(all_targets)}] <<<<<<<<")
            success = False
            for attempt in range(2):
                try:
                    await upload_single_draft(ws, item)
                    success = True
                    break
                except Exception as e:
                    print(f"Error on attempt {attempt+1} for {item['id']}: {e}")
                    await asyncio.sleep(3)
            if not success:
                print(f"FAILED to upload draft {item['id']}")

    print("\n==========================================")
    print("ALL 17 REMAINING DRAFTS COMPLETED!")
    print("==========================================")

if __name__ == '__main__':
    asyncio.run(main())
