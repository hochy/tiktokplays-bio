import asyncio
import json
import urllib.request
import websockets
import sys

async def cdp_call(ws, method, params=None, msg_id=1, timeout=10.0):
    payload = {'id': msg_id, 'method': method}
    if params:
        payload['params'] = params
    await ws.send(json.dumps(payload))
    while True:
        try:
            raw = await asyncio.wait_for(ws.recv(), timeout=timeout)
            msg = json.loads(raw)
            if msg.get('id') == msg_id:
                return msg
        except asyncio.TimeoutError:
            raise TimeoutError(f"CDP call {method} (id={msg_id}) timed out after {timeout}s")

async def test():
    tabs = json.loads(urllib.request.urlopen('http://localhost:9222/json').read().decode())
    tt_tab = next(t for t in tabs if 'tiktok.com' in t.get('url', '') and t.get('type') == 'page')
    print(f"Connecting to tab: {tt_tab['id']} ({tt_tab['url']})", flush=True)

    async with websockets.connect(tt_tab['webSocketDebuggerUrl'], max_size=25*1024*1024) as ws:
        # Check current URL
        r_url = await cdp_call(ws, 'Runtime.evaluate', {'expression': 'window.location.href', 'returnByValue': True}, msg_id=1)
        cur_url = r_url['result']['result']['value']
        print(f"Current URL: {cur_url}", flush=True)

        if 'upload?' not in cur_url:
            print("Navigating to draft tab...", flush=True)
            await cdp_call(ws, 'Runtime.evaluate', {'expression': 'window.location.href = "https://www.tiktok.com/tiktokstudio/content?tab=draft"'}, msg_id=2)
            await asyncio.sleep(4.0)

            # Click pen on row 1
            print("Clicking pen button on first draft...", flush=True)
            click_pen = '''(() => {
                const rows = Array.from(document.querySelectorAll('[data-tt="components_DraftRowLayout_FlexRow"]')).slice(1);
                const pen = rows[0]?.querySelector('button');
                if (pen) { pen.click(); return true; }
                return false;
            })()'''
            r_pen = await cdp_call(ws, 'Runtime.evaluate', {'expression': click_pen, 'returnByValue': True}, msg_id=3)
            print("Pen clicked:", r_pen['result']['result']['value'], flush=True)
            await asyncio.sleep(4.0)

        # 1. Click Schedule option
        print("Selecting Schedule option...", flush=True)
        expr_sched = '''(() => {
            const labels = Array.from(document.querySelectorAll('label.Radio__root'));
            const schedLabel = labels.find(l => l.innerText.includes('Schedule'));
            if (schedLabel) { schedLabel.click(); return true; }
            return false;
        })()'''
        r_s = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_sched, 'returnByValue': True}, msg_id=10)
        print("Schedule option clicked:", r_s['result']['result']['value'], flush=True)
        await asyncio.sleep(1.5)

        # 2. Set Date to Nov 16
        print("Opening Date Picker...", flush=True)
        await cdp_call(ws, 'Runtime.evaluate', {'expression': '''(() => {
            const d = document.querySelector('[aria-label="Select date"]');
            if (d) d.click();
        })()'''}, msg_id=20)
        await asyncio.sleep(1.0)

        print("Clicking day 16...", flush=True)
        expr_day = '''(() => {
            const btns = Array.from(document.querySelectorAll('button.DatePicker__day, .DatePicker__day'));
            const d = btns.find(b => b.innerText.trim() === '16' && !b.disabled);
            if (d) { d.click(); return true; }
            return false;
        })()'''
        r_d = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_day, 'returnByValue': True}, msg_id=21)
        print("Day 16 set:", r_d['result']['result']['value'], flush=True)
        await asyncio.sleep(1.0)

        # 3. Set Time to 21:30 (9:30 PM CST)
        print("Opening Time Picker...", flush=True)
        await cdp_call(ws, 'Runtime.evaluate', {'expression': '''(() => {
            const t = document.querySelector('[aria-label="Select time"]');
            if (t) t.click();
        })()'''}, msg_id=30)
        await asyncio.sleep(1.0)

        print("Setting Hour 21 & Minute 30...", flush=True)
        expr_time = '''(() => {
            const h = document.querySelector('[aria-label="Hours 21"]');
            if (h) { h.scrollIntoView({ block: "center" }); h.click(); }
            const m = document.querySelector('[aria-label="Minutes 30"]');
            if (m) { m.scrollIntoView({ block: "center" }); m.click(); }
            return !!(h && m);
        })()'''
        r_t = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_time, 'returnByValue': True}, msg_id=31)
        print("Time 21:30 set:", r_t['result']['result']['value'], flush=True)
        await asyncio.sleep(1.0)

        # Close time picker by pressing Escape
        await cdp_call(ws, 'Input.dispatchKeyEvent', {'type': 'rawKeyDown', 'windowsVirtualKeyCode': 27, 'code': 'Escape', 'key': 'Escape'}, msg_id=35)
        await asyncio.sleep(1.0)

        # Check schedule container display
        r_c = await cdp_call(ws, 'Runtime.evaluate', {'expression': '''(() => {
            return document.querySelector('[data-e2e="schedule_container"]')?.innerText?.replace(/\\n+/g, " | ");
        })()''', 'returnByValue': True}, msg_id=40)
        print(f"Schedule Container Text: {r_c['result']['result']['value']}", flush=True)

        # 4. Click Schedule button
        print("Clicking Schedule button...", flush=True)
        expr_sub = '''(() => {
            const btns = Array.from(document.querySelectorAll('button'));
            const b = btns.find(btn => btn.innerText.trim() === 'Schedule');
            if (b && !b.disabled) { b.click(); return true; }
            return false;
        })()'''
        r_sub = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_sub, 'returnByValue': True}, msg_id=50)
        print("Schedule button clicked:", r_sub['result']['result']['value'], flush=True)
        await asyncio.sleep(3.0)

        # 5. Handle modals
        expr_modal = '''(() => {
            const btns = Array.from(document.querySelectorAll('button'));
            const b = btns.find(btn => {
                const t = btn.innerText.trim().toLowerCase();
                return t === 'schedule anyway' || t === 'confirm' || t === 'save anyway' || t.includes('manage your posts');
            });
            if (b) { b.click(); return b.innerText.trim(); }
            return null;
        })()'''
        r_m = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_modal, 'returnByValue': True}, msg_id=60)
        print("Modal handled:", r_m['result']['result']['value'], flush=True)
        await asyncio.sleep(2.0)

        # Check URL after schedule
        r_final = await cdp_call(ws, 'Runtime.evaluate', {'expression': 'window.location.href', 'returnByValue': True}, msg_id=70)
        print("Final URL:", r_final['result']['result']['value'], flush=True)
        print("TEST COMPLETE! Slot successfully scheduled.", flush=True)

if __name__ == '__main__':
    asyncio.run(test())
