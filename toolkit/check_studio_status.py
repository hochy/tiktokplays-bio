import asyncio
import json
import urllib.request
import websockets

async def cdp_call(ws, method, params=None, msg_id=1):
    payload = {'id': msg_id, 'method': method}
    if params:
        payload['params'] = params
    await ws.send(json.dumps(payload))
    while True:
        msg = json.loads(await ws.recv())
        if msg.get('id') == msg_id:
            return msg

async def check():
    tabs = json.loads(urllib.request.urlopen('http://localhost:9222/json').read().decode())
    tt_tab = next(t for t in tabs if 'tiktok.com' in t.get('url', '') and t.get('type') == 'page')
    
    async with websockets.connect(tt_tab['webSocketDebuggerUrl'], max_size=25*1024*1024) as ws:
        r1 = await cdp_call(ws, 'Runtime.evaluate', {'expression': 'window.location.href', 'returnByValue': True}, msg_id=1)
        url = r1['result']['result']['value']
        
        expr = '''(() => {
            const tabs = Array.from(document.querySelectorAll('*')).filter(e => e.children.length === 0 && (e.innerText?.includes('Posts') || e.innerText?.includes('Drafts'))).map(e => e.innerText.trim());
            const rows = Array.from(document.querySelectorAll('tr, [data-tt*="Row"], [class*="post-item"]')).map(r => r.innerText.replace(/\\n+/g, ' | ').slice(0, 150));
            return { tabs, rowsCount: rows.length, topRows: rows.slice(0, 8) };
        })()'''
        r2 = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr, 'returnByValue': True}, msg_id=2)
        data = r2['result']['result']['value']
        
        print("URL:", url)
        print("Summary:", json.dumps(data, indent=2))

if __name__ == '__main__':
    asyncio.run(check())
