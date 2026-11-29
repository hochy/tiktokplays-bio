---
name: carrd-back-to-top
description: Add a floating back-to-top button to a Carrd site that appears after scrolling and smoothly scrolls visitors to the top of the page. Use this skill when someone asks for a back to top button, scroll to top, floating up arrow, return to top, or scroll up button on their Carrd site. Always read carrd-base.md first.
---

# Back to Top Button

Adds a floating button in the bottom-right corner that appears after scrolling down and smoothly scrolls the visitor back to the top when clicked. Fully code-generated — no Carrd elements needed.

## Before generating code, read:
- `carrd-base.md` — for Carrd DOM structure and targeting patterns

## What to ask the user:
1. When should the button appear? (default: after scrolling 300px)
2. Style: arrow icon, text ("Top"), or custom?
3. Position: bottom-right (default), bottom-left?
4. Colors: button background, icon/text color?
5. Shape: circle (default) or rounded rectangle?

## How it works:
- Code generates a fixed-position button in the corner of the page
- Button starts hidden with `opacity: 0; pointer-events: none`
- Scroll listener shows the button after passing the threshold
- Click triggers `window.scrollTo({ top: 0, behavior: 'smooth' })`
- Fully self-contained — just paste and publish

## Implementation notes:
- Use `position: fixed; bottom: 20px; right: 20px`
- Z-index should be `9980` — below nav but above content
- Transition opacity for smooth show/hide
- Use a simple SVG arrow icon inline — no external dependencies
- Add hover effect (slight scale or color change)
- Use `window.pageYOffset` or `document.documentElement.scrollTop` for scroll position
- Debounce the scroll listener with `requestAnimationFrame` for performance

## Code structure:

```
<style>
  .claurrd-btt {
    position: fixed; bottom: 20px; right: 20px;
    opacity: 0; pointer-events: none;
    transition: opacity 0.3s ease;
    z-index: 9980;
  }
  .claurrd-btt.visible { opacity: 1; pointer-events: auto; }
</style>

<button class="claurrd-btt" aria-label="Back to top">↑</button>

<script>
  // Scroll listener: show/hide button based on scroll position
  // Click handler: smooth scroll to top
</script>
```

## Embed instructions:
- Embed → Code → Hidden → Body End
- No classes needed — works immediately after pasting
