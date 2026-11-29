---
name: carrd-popup-modal
description: Create a popup modal or overlay for a Carrd site that appears on button click, after a time delay, or on exit intent. Use this skill when someone asks for a popup, modal, overlay, lightbox, email capture popup, announcement popup, exit intent popup, or dialog box on their Carrd site. Always read carrd-base.md first.
---

# Popup Modal

Creates a popup/modal overlay that can be triggered by clicking a button, after a time delay, or when the user moves their mouse toward the browser bar (exit intent). The modal content is fully code-generated.

## Before generating code, read:
- `carrd-base.md` — for Carrd DOM structure and targeting patterns

## What to ask the user:
1. What triggers the popup? (button click, time delay, exit intent, or combination)
2. What content goes in the popup? (text, a form embed, an image, a CTA?)
3. If button-triggered: which Carrd button should open it? (user adds class `popup-trigger`)
4. If time-delayed: how many seconds after page load?
5. Should the popup show only once per session or every visit?
6. Style: colors, rounded corners, max width, with/without overlay dimming?

## How it works:
- Code generates a semi-transparent backdrop overlay and a centered modal box
- Trigger depends on user choice: click handler on `.popup-trigger`, `setTimeout`, or `mouseleave` on `document`
- Close via X button, clicking the backdrop, or pressing Escape
- Optional: `sessionStorage` flag to only show once per session

## Implementation notes:
- Backdrop: `position: fixed; inset: 0; background: rgba(0,0,0,0.5); z-index: 99990`
- Modal: `position: fixed; z-index: 99995; top: 50%; left: 50%; transform: translate(-50%, -50%)`
- Add `overflow: hidden` to body when open
- Animate in with opacity + slight scale transition
- For exit intent: listen to `mouseleave` on `document.documentElement` and check `e.clientY < 0`
- Exit intent should only fire once — set a flag after first trigger
- For session-once behavior: check `sessionStorage.getItem('claurrd-popup-shown')`

## Code structure:

```
<style>
  .claurrd-popup-backdrop { position: fixed; inset: 0; background: rgba(0,0,0,0.5); z-index: 99990; display: none; }
  .claurrd-popup-modal { position: fixed; z-index: 99995; /* centered */ display: none; }
  .claurrd-popup-backdrop.open, .claurrd-popup-modal.open { display: block; }
  .claurrd-popup-close { position: absolute; top: 8px; right: 12px; cursor: pointer; }
</style>

<div class="claurrd-popup-backdrop"></div>
<div class="claurrd-popup-modal">
  <span class="claurrd-popup-close">✕</span>
  <!-- Modal content here -->
</div>

<script>
  // Open: triggered by click / delay / exit intent
  // Close: X button, backdrop click, Escape key
  // Optional: sessionStorage check
</script>
```

## Embed instructions:
- Embed → Code → Hidden → Body End
- If button-triggered: user adds class `popup-trigger` to their Carrd button
