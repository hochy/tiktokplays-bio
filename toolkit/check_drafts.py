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
    tt_tab = next((t for t in tabs if 'tiktok.com' in t.get('url', '') and t.get('type') == 'page'), None)
    if not tt_tab:
        print("No TikTok tab found")
        return
        
    print(f"Connecting to tab: {tt_tab['id']} ({tt_tab['url']})")
    async with websockets.connect(tt_tab['webSocketDebuggerUrl'], max_size=25*1024*1024) as ws:
        res = await cdp_call(ws, 'Runtime.evaluate', {'expression': 'window.location.href', 'returnByValue': True}, msg_id=1)
        url = res['result']['result']['value']
        print(f"Current URL: {url}")
        
        if '/tiktokstudio/content' not in url:
            print("Navigating to /tiktokstudio/content...")
            await cdp_call(ws, 'Page.navigate', {'url': 'https://www.tiktok.com/tiktokstudio/content'}, msg_id=2)
            await asyncio.sleep(4)
            
        expr = '''
        (() => {
            const tabs = Array.from(document.querySelectorAll('div, span, button, a'));
            const draftsTab = tabs.find(el => el.innerText && el.innerText.trim().startsWith('Drafts') && el.offsetParent !== null);
            if (draftsTab) draftsTab.click();
            
            return {
                title: document.title,
                url: window.location.href,
                text: document.body.innerText.slice(0, 4000)
            };
        })()
        '''
        res = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr, 'returnByValue': True}, msg_id=3)
        val = res['result']['result']['value']
        print("Drafts page preview:")
        print(val['text'])

if __name__ == '__main__':
    asyncio.run(check())
