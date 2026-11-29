---
name: carrd-general
description: Set up the core CLAURRD experience: retro pixel cursor, marquee scrolling text bar, dark mode toggle with marquee support, no-underline link styling, and copyable command boxes. Use this skill when someone asks for "CLAURRD", "set up CLAURRD", "build a CLAURRD site", "full CLAURRD experience", or wants the CLAURRD aesthetic as a foundation. Always read carrd-base.md first.
---

# General CLAURRD Foundation

Complete starter pack with all the essential CLAURRD components: retro pixel cursor, scrolling marquee, dark mode toggle, link styling, and copyable command boxes. Perfect as a foundation for other Claurrd skills.

## Before generating code, read:
- `carrd-base.md` — for Carrd DOM structure and critical patterns

## What to ask the user:
1. Do you want all CLAURRD components, or just some? (cursor, marquee, dark mode, etc.)
2. Dark mode colors: background, text, container backgrounds, link colors?
3. Marquee text: what message(s) should scroll across the top?
4. Should the marquee appear in light mode, dark mode, or both?
5. Link styling: should we remove underlines globally?
6. Copyable command styling: do you want this enabled for `.copyable-command` elements?

## How it works:

This embed provides a complete CLAURRD aesthetic package:

1. **Retro Pixel Cursor** — Custom 8-bit arrow cursor sitewide, with dark mode inversion
2. **Marquee Scrolling Text** — Fixed bar at top with auto-scrolling messages
3. **Dark Mode Toggle** — Button to switch light/dark theme, persists in session
4. **No Underline Links** — Removes underlines from code in links (aggressive CSS)
5. **Copyable Command Boxes** — Styled copy-to-clipboard boxes with "Copy" button and "✓ Copied" feedback

## Implementation notes (CRITICAL):

### Component Order Matters
Load components in this order for best results:
1. Cursor (CSS only, no JS dependencies)
2. Marquee (CSS + JS, needs early access to body)
3. Dark Mode Toggle (JS that applies to all elements)
4. Link Styling (CSS that works independently)
5. Copyable Commands (JS that requires DOM ready)

### Dark Mode + Marquee Integration
The marquee must change colors when dark mode toggles:
```javascript
// When toggling dark mode:
var marquee = document.querySelector('.claurrd-marquee-wrap');
marquee.style.setProperty('background', darkMode ? '#1a1a1a' : '#c0c0c0', 'important');
```

### Draggable Element Conflict
If users also embed the draggable skill, copyable-command boxes must be excluded from dragging:
```javascript
if (e.target.closest('a, button, input, textarea, select, form, .copyable-command')) return;
```
Document this in the skill description.

### Cursor in Dark Mode
The cursor SVG should invert colors in dark mode. Two cursor data URIs are needed:
- Light mode: black outline, white fill
- Dark mode: white outline, black fill

### Link Underlines (Aggressive CSS Required)
Carrd's link underlines are stubborn. Need to target:
- `a` with all pseudo-states (`:hover`, `:visited`, `:active`, `:focus`)
- `a code`, `a strong`, `a code:hover` (nested elements)
- All with `!important` flag

### Copyable Command + Draggable Conflict
When a copyable-command is inside a draggable container:
- Clicking to copy should NOT trigger drag
- Use `touch-action: manipulation` on copyable-command
- Exclude from draggable listeners (see above)

## Code structure:

```
<style>
  /* 8-BIT PIXEL CURSOR */
  *, a, button { cursor: url("data:...") 0 0, auto !important; }
  body.claurrd-dark *, body.claurrd-dark a { cursor: url("data:...inverted...") 0 0, auto !important; }

  /* MARQUEE SCROLLING TEXT — TOP */
  .claurrd-marquee-wrap { position: fixed; top: 0; left: 0; width: 100%; ... }
  body { padding-top: 36px !important; }
  body.claurrd-dark .claurrd-marquee-wrap { background: #1a1a1a; }

  /* DARK MODE OVERRIDES */
  body.claurrd-dark { background: #111 !important; }
  body.claurrd-dark h1, body.claurrd-dark p, body.claurrd-dark a { color: #f0f0f0 !important; }

  /* DARK MODE TOGGLE BUTTON */
  .claurrd-darkmode-btn { position: fixed; top: 44px; right: 12px; ... }

  /* NO UNDERLINE FOR LINKS */
  a { text-decoration: none !important; border-bottom: none !important; }
  a:hover, a:visited, a:active, a:focus { text-decoration: none !important; }
  a code { text-decoration: none !important; }

  /* COPYABLE COMMAND */
  .copyable-command { background-color: #b8b8b8; border: 1px solid #999; ... }
  .copyable-command::after { content: var(--copy-text, 'Copy'); ... }
  body.claurrd-dark .copyable-command { background-color: #1a1a1a; font-weight: 400; }
</style>

<!-- Marquee bar at top -->
<div class="claurrd-marquee-wrap">...</div>

<!-- Dark mode toggle button -->
<button class="claurrd-darkmode-btn">☀</button>

<script>
(function() {
  // Marquee animation setup
  // Dark mode toggle listener
  // Container background override on dark toggle
  // Copyable command click handler with "Copied" feedback
})();
</script>
```

## What user needs to do:

1. **Optional: Add class `card` to containers** that should change in dark mode
2. **Optional: Paste content in marquee messages array** to customize scrolling text
3. **Optional: Create `<span class="copyable-command">` elements** for copy-to-clipboard boxes
4. **That's it!** Everything else works automatically

## Combining with other skills:

- **+ Sticky Nav**: Works seamlessly. Nav will appear below the marquee (padding-top handles this)
- **+ Draggable Containers**: Exclude copyable-command from dragging by adding it to the exclude selector
- **+ Dark Mode Toggle** (if separate): Remove the dark mode code from general-claurrd, use the standalone skill instead
- **+ Scroll Animations**: Works independently, no conflicts
- **+ FAQ Accordion**: No conflicts, can use in same site

## Customization points in code:

```javascript
// CUSTOMIZE: Marquee messages
var messages = [
  'Free AI skills for Carrd',
  'Sticky navbars',
  'Dark mode toggles',
  'Copyable commands',
  // Add more...
];

// CUSTOMIZE: Dark mode colors
var darkBg = '#111';
var darkText = '#f0f0f0';
var darkContainerBg = '#1e1e1e';

// CUSTOMIZE: Copy button text and color
var copyButtonText = 'Copy';
var copyButtonColor = '#3a3a3a'; // light mode
var copyButtonColorDark = '#C8C8C8'; // dark mode
```

## Embed instructions:
- Embed → Code → Hidden → **Body End**
- No classes needed — all components load automatically
- Optional: add `class="card"` to containers that should change in dark mode
- Optional: add `<span class="copyable-command">your command here</span>` for copy boxes

## Z-index note:
- Marquee: `z-index: 9998`
- Dark mode toggle button: `z-index: 9999`
- This sits above all other page content but below modals (9995+)