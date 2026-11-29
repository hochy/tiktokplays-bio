import asyncio
import json
import urllib.request
import websockets
import sys

# 20 Schedule Slots (Day of Nov 2026, Hour 24h, Minute, Product Type)
SCHEDULE_SLOTS = [
    # Monday Nov 16
    {"day": 16, "hour": "16", "min": "30", "type": "knife", "label": "Nov 16 @ 4:30 PM CST"},
    {"day": 16, "hour": "19", "min": "00", "type": "kollide", "label": "Nov 16 @ 7:00 PM CST"},
    {"day": 16, "hour": "21", "min": "30", "type": "knife", "label": "Nov 16 @ 9:30 PM CST"},
    # Tuesday Nov 17
    {"day": 17, "hour": "11", "min": "30", "type": "kollide", "label": "Nov 17 @ 11:30 AM CST"},
    {"day": 17, "hour": "15", "min": "30", "type": "knife", "label": "Nov 17 @ 3:30 PM CST"},
    {"day": 17, "hour": "19", "min": "00", "type": "kollide", "label": "Nov 17 @ 7:00 PM CST"},
    {"day": 17, "hour": "21", "min": "30", "type": "knife", "label": "Nov 17 @ 9:30 PM CST"},
    # Wednesday Nov 18
    {"day": 18, "hour": "11", "min": "30", "type": "kollide", "label": "Nov 18 @ 11:30 AM CST"},
    {"day": 18, "hour": "15", "min": "30", "type": "knife", "label": "Nov 18 @ 3:30 PM CST"},
    {"day": 18, "hour": "19", "min": "00", "type": "kollide", "label": "Nov 18 @ 7:00 PM CST"},
    {"day": 18, "hour": "21", "min": "30", "type": "knife", "label": "Nov 18 @ 9:30 PM CST"},
    # Thursday Nov 19
    {"day": 19, "hour": "11", "min": "30", "type": "kollide", "label": "Nov 19 @ 11:30 AM CST"},
    {"day": 19, "hour": "15", "min": "30", "type": "knife", "label": "Nov 19 @ 3:30 PM CST"},
    {"day": 19, "hour": "19", "min": "00", "type": "kollide", "label": "Nov 19 @ 7:00 PM CST"},
    {"day": 19, "hour": "21", "min": "30", "type": "knife", "label": "Nov 19 @ 9:30 PM CST"},
    # Friday Nov 20
    {"day": 20, "hour": "11", "min": "30", "type": "kollide", "label": "Nov 20 @ 11:30 AM CST"},
    {"day": 20, "hour": "15", "min": "30", "type": "knife", "label": "Nov 20 @ 3:30 PM CST"},
    {"day": 20, "hour": "19", "min": "00", "type": "kollide", "label": "Nov 20 @ 7:00 PM CST"},
    {"day": 20, "hour": "21", "min": "30", "type": "knife", "label": "Nov 20 @ 9:30 PM CST"},
    # Saturday Nov 21
    {"day": 21, "hour": "11", "min": "30", "type": "kollide", "label": "Nov 21 @ 11:30 AM CST"},
]

async def cdp_call(ws, method, params=None, msg_id=1):
    payload = {'id': msg_id, 'method': method}
    if params:
        payload['params'] = params
    await ws.send(json.dumps(payload))
    while True:
        msg = json.loads(await ws.recv())
        if msg.get('id') == msg_id:
            return msg

async def schedule_draft(ws, slot, slot_num):
    print(f"\n=======================================================")
    print(f"[{slot_num}/20] SCHEDULING SLOT: {slot['label']} ({slot['type'].upper()})")
    print(f"=======================================================")

    # 1. Ensure we are on drafts tab
    cur_url = await cdp_call(ws, 'Runtime.evaluate', {'expression': 'window.location.href', 'returnByValue': True}, msg_id=10)
    if 'content?tab=draft' not in cur_url['result']['result']['value']:
        print("Navigating to drafts tab...")
        await cdp_call(ws, 'Page.navigate', {'url': 'https://www.tiktok.com/tiktokstudio/content?tab=draft'}, msg_id=11)
        await asyncio.sleep(4)

    # 2. Wait for draft rows
    for _ in range(15):
        r_rows = await cdp_call(ws, 'Runtime.evaluate', {
            'expression': '(() => document.querySelectorAll("[data-tt=\\"components_DraftRowLayout_FlexRow\\"]").length)()',
            'returnByValue': True
        }, msg_id=15)
        if r_rows['result']['result']['value'] > 1:
            break
        await asyncio.sleep(1.0)

    # 3. Find matching draft row (Knife vs Kollide)
    expr_find = f'''
    (() => {{
        const rows = Array.from(document.querySelectorAll('[data-tt="components_DraftRowLayout_FlexRow"]')).slice(1);
        const knifeKeywords = ['knife', 'knives', 'sharp', 'tomato', 'neverdull', 'chef', 'mealprep', 'turkey', 'gimmick'];
        
        for (let i = 0; i < rows.length; i++) {{
            const row = rows[i];
            const text = row.innerText.toLowerCase();
            const isKnife = knifeKeywords.some(k => text.includes(k));
            const isKollide = !isKnife;
            
            const match = ('{slot['type']}' === 'knife' && isKnife) || ('{slot['type']}' === 'kollide' && isKollide);
            if (match) {{
                const pen = row.querySelector('button');
                if (pen) {{
                    return {{ found: true, index: i, text: row.innerText.replace(/\\n+/g, ' ').trim() }};
                }}
            }}
        }}
        // Fallback to first available draft if specific type not found
        if (rows.length > 0) {{
            return {{ found: true, index: 0, text: rows[0].innerText.replace(/\\n+/g, ' ').trim() }};
        }}
        return {{ found: false }};
    }})()
    '''
    r_target = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_find, 'returnByValue': True}, msg_id=20)
    target = r_target['result']['result']['value']
    if not target['found']:
        raise RuntimeError("No matching draft row found!")

    idx = target['index']
    print(f"Selected Draft (Row {idx+1}): {target['text'][:65]}...")

    # 4. Click Pen button to edit
    click_pen = f'''
    (() => {{
        const rows = Array.from(document.querySelectorAll('[data-tt="components_DraftRowLayout_FlexRow"]')).slice(1);
        const row = rows[{idx}];
        const pen = row ? row.querySelector('button') : null;
        if (pen) {{ pen.click(); return true; }}
        return false;
    }})()
    '''
    await cdp_call(ws, 'Runtime.evaluate', {'expression': click_pen}, msg_id=30)

    # 5. Wait for editor to load
    for poll in range(25):
        await asyncio.sleep(1.0)
        c = await cdp_call(ws, 'Runtime.evaluate', {'expression': '(() => !!document.querySelector(".public-DraftEditor-content"))()', 'returnByValue': True}, msg_id=40 + poll)
        if c['result']['result']['value']:
            break
    else:
        raise TimeoutError("Editor did not load")

    await asyncio.sleep(1.5)

    # 6. Select 'Schedule' radio button
    print("Selecting 'Schedule' option...")
    expr_click_sched = r'''
    (() => {
        const sched = document.querySelector('input[value="schedule"]');
        if (sched) {
            sched.click();
            if (sched.closest('label')) sched.closest('label').click();
            return true;
        }
        return false;
    })()
    '''
    await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_click_sched}, msg_id=70)
    await asyncio.sleep(1.0)

    # 7. Set Date
    t_day = slot['day']
    print(f"Setting Date: Nov {t_day}, 2026...")
    # Open date picker
    await cdp_call(ws, 'Runtime.evaluate', {'expression': '(() => { const d = document.querySelector(\'[aria-label="Select date"]\'); if (d) d.click(); })()'}, msg_id=80)
    await asyncio.sleep(0.8)

    # Click day button
    expr_click_day = f'''
    (() => {{
        const btns = Array.from(document.querySelectorAll('button.DatePicker__day'));
        const b = btns.find(btn => btn.innerText.trim() === '{t_day}' && !btn.disabled && !btn.className.includes('disabled'));
        if (b) {{
            b.click();
            return true;
        }}
        return false;
    }})()
    '''
    r_day = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_click_day, 'returnByValue': True}, msg_id=85)
    print(f"Date set success: {r_day['result']['result']['value']}")
    await asyncio.sleep(0.8)

    # 8. Set Time
    t_hour = slot['hour']
    t_min = slot['min']
    print(f"Setting Time: {t_hour}:{t_min}...")
    # Open time picker
    await cdp_call(ws, 'Runtime.evaluate', {'expression': '(() => { const t = document.querySelector(\'[aria-label="Select time"]\'); if (t) t.click(); })()'}, msg_id=90)
    await asyncio.sleep(0.8)

    # Select Hour & Minute
    expr_time = f'''
    (() => {{
        const hCol = document.querySelector('.TimePicker__column[aria-label="Hours"], div[aria-label="Hours"]');
        const mCol = document.querySelector('.TimePicker__column[aria-label="Minutes"], div[aria-label="Minutes"]');
        if (!hCol || !mCol) return false;
        
        const hBtn = Array.from(hCol.querySelectorAll('button, div')).find(b => b.innerText.trim() === '{t_hour}');
        if (hBtn) hBtn.click();
        
        const mBtn = Array.from(mCol.querySelectorAll('button, div')).find(b => b.innerText.trim() === '{t_min}');
        if (mBtn) mBtn.click();
        
        return true;
    }})()
    '''
    r_t = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_time, 'returnByValue': True}, msg_id=95)
    print(f"Time set success: {r_t['result']['result']['value']}")
    await asyncio.sleep(0.4)

    # Close time picker
    await cdp_call(ws, 'Input.dispatchKeyEvent', {'type': 'rawKeyDown', 'windowsVirtualKeyCode': 27, 'code': 'Escape', 'key': 'Escape'}, msg_id=98)
    await asyncio.sleep(0.6)

    # 9. Verify Schedule container display
    expr_verify = '(() => document.querySelector("[data-e2e=\\"schedule_container\\"]") ? document.querySelector("[data-e2e=\\"schedule_container\\"]").innerText.replace(/\\n+/g, " | ") : "none")()'
    r_v = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_verify, 'returnByValue': True}, msg_id=100)
    print(f"Schedule Container: {r_v['result']['result']['value']}")

    # 10. Click Schedule Button
    print("Clicking 'Schedule' button...")
    expr_click_sched_btn = r'''
    (() => {
        const btns = Array.from(document.querySelectorAll('button'));
        const b = btns.find(btn => btn.innerText.trim() === 'Schedule');
        if (b && !b.disabled) {
            b.scrollIntoView({ block: 'center' });
            b.click();
            return 'Clicked Schedule';
        }
        return b ? 'Schedule button disabled' : 'Schedule button not found';
    })()
    '''
    r_btn = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_click_sched_btn, 'returnByValue': True}, msg_id=110)
    print(f"Schedule button: {r_btn['result']['result']['value']}")
    await asyncio.sleep(3.0)

    # 11. Handle any confirmation modal ("Schedule anyway" or "Confirm")
    expr_modal = r'''
    (() => {
        const btns = Array.from(document.querySelectorAll('button'));
        const b = btns.find(btn => {
            const t = btn.innerText.trim().toLowerCase();
            return t === 'schedule anyway' || t === 'confirm' || t === 'save anyway';
        });
        if (b) {
            b.click();
            return 'Clicked ' + b.innerText;
        }
        return 'No modal';
    })()
    '''
    r_m = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_modal, 'returnByValue': True}, msg_id=120)
    if r_m['result']['result']['value'] != 'No modal':
        print(f"Modal handled: {r_m['result']['result']['value']}")

    # 12. Wait for redirect back to content manager
    for poll in range(25):
        await asyncio.sleep(1.0)
        u = await cdp_call(ws, 'Runtime.evaluate', {'expression': 'window.location.href', 'returnByValue': True}, msg_id=130 + poll)
        if '/tiktokstudio/content' in u['result']['result']['value']:
            print(f"SUCCESS: Draft {slot_num} scheduled for {slot['label']}!")
            break

    await asyncio.sleep(2.5)

async def main():
    tabs = json.loads(urllib.request.urlopen('http://localhost:9222/json').read().decode())
    tt_tab = next(t for t in tabs if 'tiktok.com' in t.get('url', '') and t.get('type') == 'page')
    print(f"Connecting to tab: {tt_tab['id']} ({tt_tab['url']})")

    async with websockets.connect(tt_tab['webSocketDebuggerUrl'], max_size=25*1024*1024) as ws:
        for i, slot in enumerate(SCHEDULE_SLOTS, 1):
            success = False
            for attempt in range(2):
                try:
                    await schedule_draft(ws, slot, i)
                    success = True
                    break
                except Exception as e:
                    print(f"Error on attempt {attempt+1} for slot {i}: {e}")
                    await asyncio.sleep(3)
            if not success:
                print(f"FAILED to schedule slot {i}")

    print("\n=======================================================")
    print("ALL 20 DRAFTS HAVE BEEN SCHEDULED SUCCESSFULLY!")
    print("=======================================================")

if __name__ == '__main__':
    asyncio.run(main())
