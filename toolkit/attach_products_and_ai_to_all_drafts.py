import asyncio
import json
import urllib.request
import websockets
import sys

async def cdp_call(ws, method, params=None, msg_id=1):
    payload = {'id': msg_id, 'method': method}
    if params:
        payload['params'] = params
    await ws.send(json.dumps(payload))
    while True:
        msg = json.loads(await ws.recv())
        if msg.get('id') == msg_id:
            return msg

async def process_all_drafts():
    tabs = json.loads(urllib.request.urlopen('http://localhost:9222/json').read().decode())
    tt_tab = next(t for t in tabs if 'tiktok.com' in t.get('url', '') and t.get('type') == 'page')
    print(f"Connecting to tab: {tt_tab['id']}")

    # Already completed: the 2 drafts we tested earlier
    processed_draft_snippets = set()

    async with websockets.connect(tt_tab['webSocketDebuggerUrl'], max_size=25*1024*1024) as ws:
        # Ensure we are on drafts page
        await cdp_call(ws, 'Page.navigate', {'url': 'https://www.tiktok.com/tiktokstudio/content?tab=draft'}, msg_id=1)
        await asyncio.sleep(4)

        while len(processed_draft_snippets) < 20:
            # Wait for rows to be present
            for _ in range(15):
                r_rows = await cdp_call(ws, 'Runtime.evaluate', {
                    'expression': '(() => document.querySelectorAll("[data-tt=\\"components_DraftRowLayout_FlexRow\\"]").length)()',
                    'returnByValue': True
                }, msg_id=10)
                if r_rows['result']['result']['value'] > 1:
                    break
                await asyncio.sleep(1.0)

            # Find the first row that is NOT in processed_draft_snippets
            expr_find_unprocessed = r'''
            (() => {
                const rows = Array.from(document.querySelectorAll('[data-tt="components_DraftRowLayout_FlexRow"]')).slice(1);
                return rows.map((r, i) => {
                    const pen = r.querySelector('button');
                    return {
                        index: i,
                        text: r.innerText.replace(/\n+/g, ' ').trim(),
                        hasPen: !!pen
                    };
                });
            })()
            '''
            r_all_rows = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_find_unprocessed, 'returnByValue': True}, msg_id=20)
            rows_data = r_all_rows['result']['result']['value']

            # Locate first unprocessed row
            target_row = None
            for row in rows_data:
                snippet = row['text'][:50]
                if snippet not in processed_draft_snippets:
                    target_row = row
                    break

            if not target_row:
                print("\nNo more unprocessed drafts found!")
                break

            target_idx = target_row['index']
            full_text = target_row['text']
            snippet = full_text[:50]

            print(f"\n==========================================")
            print(f">>>>> [{len(processed_draft_snippets) + 1}/20] Processing Draft (Row {target_idx + 1}) <<<<<")
            print(f"Draft: {full_text[:75]}...")
            print(f"==========================================")

            # Determine product target
            knife_keywords = ['knife', 'knives', 'sharp', 'tomato', 'neverdull', 'chef', 'mealprep', 'turkey', 'gimmick']
            is_knife = any(k in full_text.lower() for k in knife_keywords)
            target_product = "Ninja NeverDull" if is_knife else "Kollide"
            print(f"Assigned Product: {target_product}")

            # Click pen button for this row
            click_pen_expr = f'''
            (() => {{
                const rows = Array.from(document.querySelectorAll('[data-tt="components_DraftRowLayout_FlexRow"]')).slice(1);
                const row = rows[{target_idx}];
                const pen = row ? row.querySelector('button') : null;
                if (pen) {{ pen.click(); return true; }}
                return false;
            }})()
            '''
            await cdp_call(ws, 'Runtime.evaluate', {'expression': click_pen_expr}, msg_id=30)

            # Wait for editor to load
            for poll in range(25):
                await asyncio.sleep(1.0)
                check_ed = '(() => !!document.querySelector(".public-DraftEditor-content"))()'
                c = await cdp_call(ws, 'Runtime.evaluate', {'expression': check_ed, 'returnByValue': True}, msg_id=40 + poll)
                if c['result']['result']['value']:
                    break
            else:
                print("Error: Editor timed out, skipping")
                processed_draft_snippets.add(snippet)
                continue

            await asyncio.sleep(1.0)

            # 1. Expand Show more and ensure AI toggle is ON
            expr_ai_check = r'''
            (() => {
                const all = Array.from(document.querySelectorAll('*'));
                const sm = all.find(e => e.children.length === 0 && e.innerText && e.innerText.trim() === 'Show more');
                if (sm) sm.click();
                
                const aiText = all.find(e => e.children.length === 0 && e.innerText && e.innerText.trim() === 'AI-generated content');
                if (!aiText) return 'No AI text';
                let parent = aiText;
                for (let i = 0; i < 4; i++) {
                    if (parent.parentElement) parent = parent.parentElement;
                }
                const sw = parent.querySelector('input[type="checkbox"], [role="switch"]');
                if (sw && !sw.checked) {
                    sw.click();
                    return 'Turned AI ON';
                }
                return sw ? 'AI is ON' : 'No switch';
            })()
            '''
            r_ai = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_ai_check, 'returnByValue': True}, msg_id=70)
            print(f"AI Toggle: {r_ai['result']['result']['value']}")

            # 2. Check if product link is already attached
            expr_has_link = r'''
            (() => {
                const all = Array.from(document.querySelectorAll('*'));
                const addLinkText = all.find(e => e.children.length === 0 && e.innerText && e.innerText.trim() === 'Add link');
                if (!addLinkText) return false;
                let parent = addLinkText;
                for (let i = 0; i < 4; i++) {
                    if (parent.parentElement) parent = parent.parentElement;
                }
                const text = parent.innerText;
                return text.includes('Ninja NeverDull') || text.includes('Kollide');
            })()
            '''
            r_link = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_has_link, 'returnByValue': True}, msg_id=80)
            if r_link['result']['result']['value']:
                print("Product link already attached! Re-saving draft...")
            else:
                # 3. Attach Product Link
                print(f"Attaching product: {target_product}...")
                # Click Add button under Add link
                expr_click_add = r'''
                (() => {
                    const all = Array.from(document.querySelectorAll('*'));
                    const addLinkText = all.find(e => e.children.length === 0 && e.innerText && e.innerText.trim() === 'Add link');
                    if (!addLinkText) return false;
                    let parent = addLinkText;
                    for (let i = 0; i < 4; i++) {
                        if (parent.parentElement) parent = parent.parentElement;
                    }
                    const btn = Array.from(parent.querySelectorAll('button')).find(b => b.innerText.trim() === 'Add');
                    if (btn) { btn.click(); return true; }
                    return false;
                })()
                '''
                await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_click_add}, msg_id=100)
                await asyncio.sleep(1.5)

                # Modal 0: Click Next (.TUXButton--primary)
                await cdp_call(ws, 'Runtime.evaluate', {'expression': '(() => { const b = document.querySelector(".TUXButton--primary"); if (b) b.click(); })()'}, msg_id=110)
                await asyncio.sleep(2.0)

                # Modal 1: Select target product radio & click Next
                expr_select_prod = f'''
                (() => {{
                    const pDialog = document.querySelectorAll('[role="dialog"]')[1];
                    if (!pDialog) return 'Dialog 1 not found';
                    const rows = Array.from(pDialog.querySelectorAll('tr, [role="row"]'));
                    const targetRow = rows.find(r => r.innerText.includes({json.dumps(target_product)}));
                    if (!targetRow) return 'Product row not found';
                    const radio = targetRow.querySelector('input[type="radio"]');
                    if (radio) radio.click();
                    else targetRow.click();
                    
                    const nextBtn = Array.from(pDialog.querySelectorAll('button')).find(b => b.innerText.trim() === 'Next');
                    if (nextBtn) {{
                        nextBtn.click();
                        return 'Selected and clicked Next';
                    }}
                    return 'Next button not found';
                }})()
                '''
                r_sel = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_select_prod, 'returnByValue': True}, msg_id=120)
                print(f"Product Selection: {r_sel['result']['result']['value']}")
                await asyncio.sleep(2.0)

                # Modal 1 Step 2: Click Final Add
                expr_final_add = r'''
                (() => {
                    const pDialog = document.querySelectorAll('[role="dialog"]')[1];
                    if (!pDialog) return 'Dialog 1 not found';
                    const addBtn = Array.from(pDialog.querySelectorAll('button')).find(b => b.innerText.trim() === 'Add');
                    if (addBtn) {
                        addBtn.click();
                        return 'Clicked Final Add';
                    }
                    return 'Final Add not found';
                })()
                '''
                r_fadd = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_final_add, 'returnByValue': True}, msg_id=130)
                print(f"Final Add: {r_fadd['result']['result']['value']}")
                await asyncio.sleep(1.5)

            # 4. Save Draft
            print("Saving draft...")
            expr_save = r'''
            (() => {
                const btns = Array.from(document.querySelectorAll('button'));
                const b = btns.find(btn => btn.innerText.trim() === 'Save draft');
                if (b && !b.disabled) { b.click(); return true; }
                return false;
            })()
            '''
            await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_save}, msg_id=140)
            await asyncio.sleep(3.0)

            # Dismiss modal if any
            expr_modal = r'''
            (() => {
                const btns = Array.from(document.querySelectorAll('button'));
                const anyway = btns.find(b => b.innerText.trim() === 'Save anyway');
                if (anyway) { anyway.click(); return 'Clicked Save anyway'; }
                return window.location.href;
            })()
            '''
            r_m = await cdp_call(ws, 'Runtime.evaluate', {'expression': expr_modal, 'returnByValue': True}, msg_id=150)
            print(f"Save confirmation: {r_m['result']['result']['value']}")

            # Wait for redirect to /tiktokstudio/content?tab=draft
            for _ in range(15):
                await asyncio.sleep(1.0)
                u = await cdp_call(ws, 'Runtime.evaluate', {'expression': 'window.location.href', 'returnByValue': True}, msg_id=160)
                if '/tiktokstudio/content?tab=draft' in u['result']['result']['value']:
                    print(f"SUCCESS: Saved draft with product link!")
                    break

            processed_draft_snippets.add(snippet)
            await asyncio.sleep(2.5)

        print("\n==========================================")
        print(f"COMPLETED! Total drafts processed: {len(processed_draft_snippets)}")
        print("==========================================")

if __name__ == '__main__':
    asyncio.run(process_all_drafts())
