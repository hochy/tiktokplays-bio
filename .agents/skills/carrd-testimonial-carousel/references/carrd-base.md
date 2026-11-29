---
name: carrd-base
description: Shared knowledge about Carrd's DOM structure, element targeting, embed placement, and code injection patterns. Every Claurrd skill should read this file first before generating any code. Use this whenever building custom code for a Carrd site.
---

# Carrd Base Knowledge

Read this before generating any custom code for Carrd. These are hard-won lessons about how Carrd actually works under the hood.

## Carrd DOM Structure

Carrd generates this page hierarchy:

```
body
  div.site-wrapper
    div.site-main
      div.inner
        div#image01.image-component        ← images
        div#container01.container-component ← containers
          div.wrapper
            div.inner
              h1#text01.text-component      ← text
              div#list01.list-component     ← lists
        div#container02.container-component
          ...
```

Key element types and their classes:
- Containers: `.container-component` with IDs like `#container01`, `#container02`
- Images: `.image-component`
- Text: `.text-component`
- Lists: `.list-component`
- Buttons: `.buttons-component`
- Forms: `.form-component`
- Code elements: `<code>` tags inside text

## The .wrapper .inner Gotcha (CRITICAL)

Carrd renders container backgrounds on `.wrapper .inner` INSIDE containers, NOT on the container div itself.

**This means:**
- Setting `background` on `.container-component` alone will NOT visually change anything
- You MUST target `.container-component .wrapper` and `.container-component .inner`
- This applies to both CSS and JS overrides
- EVEN MORE IMPORTANT: CSS `!important` often LOSES to Carrd's inline styles on these elements

**Correct pattern:**

```javascript
// RIGHT — target the inner elements with JS setProperty
var inners = container.querySelectorAll('.wrapper, .inner');
inners.forEach(function(el) {
  el.style.setProperty('background', '#1e1e1e', 'important');
  el.style.setProperty('background-color', '#1e1e1e', 'important');
});
```

CSS alone is not reliable:

```css
/* WRONG — won't reliably override Carrd's inline styles */
.container-component .inner {
  background: #1e1e1e !important;
}

/* This MAY work but use JS for guaranteed success */
```

## Inline Styles Dominate (CRITICAL)

Carrd puts heavy inline `style=""` attributes on elements including:
- `opacity`
- `mask-composite`
- `mask-repeat`
- `mask-position`
- `background` / `background-color`
- `z-index`

**The hierarchy (highest to lowest specificity):**
1. Inline JS `el.style.setProperty('property', 'value', 'important')` ← **WINS**
2. Inline HTML `style=""` attributes
3. CSS `!important` in `<style>` blocks
4. Regular CSS rules

**Rule of thumb:** If you need to override a Carrd element's appearance, use JavaScript `setProperty()`. CSS alone often fails.

```javascript
// This ALWAYS works
el.style.setProperty('background', '#1e1e1e', 'important');

// This may not work if Carrd has inline styles
el.style.background = '#1e1e1e';

// This may not work either
// (CSS in <style> block)
```

## Understanding Carrd's Inline Styles

Carrd uses `mask-*` properties for clipping and `opacity` for visibility states. Example:

```html
<div style="opacity: 1; mask-composite: add; mask-repeat: no-repeat; ...">
```

When overriding, you may need to also reset mask properties:

```javascript
el.style.setProperty('background-color', '#1e1e1e', 'important');
el.style.setProperty('mask-composite', 'add', 'important'); // preserve Carrd's masking
```

## List Numbers Are Pseudo-Elements

Carrd does NOT use standard `ol > li` numbering. It uses:

```css
.list-component ol > li::before {
  content: counter(item) ".";
  color: #000000;
  font-family: 'Geist Mono', monospace;
}
```

To change list number colors, you must target `.list-component ol > li::before`. You cannot use `::marker`.

**WARNING:** Do NOT use `::marker` anywhere in a stylesheet for Carrd embeds — it can crash Carrd's CSS parser and break the entire page.

## Adding Classes to Carrd Elements

Users can add custom classes to any element: gear icon → Advanced → Classes → Add class.

This is the best way for skills to target specific elements. Common patterns:
- `draggable` — make an element draggable
- `card` — mark containers for dark mode styling
- `sticky-nav` — mark the navigation container
- `faq` — mark the FAQ container
- `fade-in`, `slide-up`, `scale-in` — scroll animation triggers
- `popup-trigger` — mark a button to trigger a modal
- `typing` — mark text for typing effect animation
- `copyable-command` — mark a command block for copy-to-clipboard

Pro Plus plan also allows custom IDs via element settings.

## Embed Placement

Carrd offers these embed placements:
- **Head** — CSS that needs to load before page renders (for cursors, fonts, initial styles)
- **Body End** — **MOST COMMON**. JS scripts that need to find DOM elements after they exist
- **Inline** — inserts code exactly where the embed sits in the page (for content like carousels)

**Always use Body End** for scripts unless there's a specific reason not to. This ensures all Carrd elements exist in the DOM when your code runs.

For extra safety, wrap JS in a `setTimeout`:

```javascript
setTimeout(function() {
  // Your code here — all Carrd elements are definitely loaded
  var navs = document.querySelectorAll('.sticky-nav');
}, 800);
```

## CSS Quirks in Carrd Embeds

**NEVER use:**
- `::marker` pseudo-element — BREAKS the stylesheet parser, can crash the entire page
- Complex `:not()` selectors with multiple classes — unreliable

**Safe to use:**
- `::before` ✓
- `::after` ✓
- Standard pseudo-classes (`:hover`, `:focus`, `:visited`)
- Media queries (`@media`)
- CSS variables (`:root { --color: #fff; }`)

**When CSS fails, use JS:**
If a CSS rule doesn't work reliably, switch to JavaScript `setProperty()`. Carrd's embed CSS parser is fragile and can silently ignore rules that conflict with its own stylesheets.

## Pointer Events for Dragging

When making elements draggable, use the modern Pointer Events API:

```javascript
el.style.touchAction = 'none'; // CRITICAL for mobile

el.addEventListener('pointerdown', function(e) {
  if (e.target.closest('a, button, input, textarea, select, form')) return; // exclude interactive elements
  
  el.setPointerCapture(e.pointerId); // captures all pointer movement
  el.style.position = 'relative';
  el.style.zIndex = '9999';
  
  startX = e.clientX;
  startY = e.clientY;
  
  e.preventDefault();
  e.stopPropagation();
}, true);

el.addEventListener('pointermove', function(e) {
  if (!isDragging) return;
  el.style.left = (elX + e.clientX - startX) + 'px';
  el.style.top = (elY + e.clientY - startY) + 'px';
  
  e.preventDefault();
  e.stopPropagation();
}, true);

el.addEventListener('pointerup', function(e) {
  el.releasePointerCapture(e.pointerId);
  isDragging = false;
}, true);

// Prevent native image dragging
el.querySelectorAll('img').forEach(function(img) {
  img.addEventListener('dragstart', function(e) { e.preventDefault(); });
});
```

Key points:
- Use `pointerdown`/`pointermove`/`pointerup` — works desktop + mobile + stylus
- `setPointerCapture` ensures pointermove fires even when cursor leaves the element
- `touch-action: none` prevents mobile browsers from scrolling instead of dragging
- Add `e.stopPropagation()` on all events to prevent Carrd's handlers from interfering
- Use third parameter `true` (capture phase) for reliability
- Check for interactive elements (links, buttons) before starting drag

## Link Styling Gotchas

**Removing underlines from code in links requires aggressive CSS:**

```css
/* Target ALL link pseudo-states */
a {
  text-decoration: none !important;
  border-bottom: none !important;
}

a:hover, a:visited, a:active, a:focus {
  text-decoration: none !important;
  border-bottom: none !important;
}

/* Target code elements inside links specifically */
a code, a:hover code, a:visited code {
  text-decoration: none !important;
  border-bottom: none !important;
}
```

**Why it's hard:** Carrd's CSS and inline styles can apply underlines at multiple levels. You may need to target:
- The `<a>` element itself
- The `<code>` inside
- The `<strong>` inside the code
- Add hover states for all of them

If CSS still doesn't work, use JS to remove styles on hover.

## Dark Mode Patterns

When implementing dark mode in Carrd:

1. **Apply to all containers first:**
```javascript
var els = document.querySelectorAll('.card .wrapper, .card .inner');
els.forEach(function(el) {
  el.style.setProperty('background', '#1e1e1e', 'important');
});
```

2. **Then clean up exceptions:**
```javascript
function clearFooter() {
  var footer = document.getElementById('footerid');
  if (footer) {
    footer.querySelectorAll('.wrapper, .inner').forEach(function(el) {
      el.style.setProperty('background', 'transparent', 'important');
    });
  }
}
```

3. **Use CSS for text, links, and pseudo-elements:**
```css
body.claurrd-dark h1, body.claurrd-dark p, body.claurrd-dark a {
  color: #f0f0f0 !important;
}

body.claurrd-dark .list-component ol > li::before {
  color: #f0f0f0 !important;
}

body.claurrd-dark .image-component img {
  filter: invert(1) !important;
}
```

**Key principle:** Use CSS for styling (text, colors, pseudo-elements), use JS for container backgrounds (because inline styles beat CSS).

## Avoiding Event Handler Conflicts

When adding interactivity, be aware that:
- Carrd may have its own click handlers on elements
- Multiple embeds' event listeners can stack
- `e.stopPropagation()` prevents bubbling up to Carrd's handlers

**Always include `stopPropagation`:**
```javascript
el.addEventListener('click', function(e) {
  e.stopPropagation(); // prevent Carrd from seeing this click
  // your code here
});
```

## Z-index Hierarchy

Use these z-index ranges to avoid conflicts:

```
z-index: 9999    ← Modals, popups, highest priority
z-index: 9995    ← Mobile menu overlays
z-index: 9990    ← Sticky navigation, fixed elements
z-index: 9980    ← Back-to-top button, lower priority floating elements
z-index: 9000+   ← Tooltips, temporary overlays
z-index: 1       ← Regular stacked content
```

Carrd's default z-indexes are usually 1 or auto, so starting at 9000+ keeps your elements on top.

## Testing Across Skills

When combining multiple Claurrd skills:
- Dark mode toggle should work with sticky nav
- Draggable containers should exclude copyable commands
- Scroll animations should not conflict with sticky nav
- Custom cursor should work with all interactive elements

Test by:
1. Adding both embeds to the same Carrd page
2. Check for visual conflicts (elements overlapping)
3. Check for event conflicts (buttons not working)
4. Check for CSS conflicts (styles overriding each other)

## Standard Code Output Format

Every skill should output code in this format:

```html
<!--
  CLAURRD — [Component Name]
  Embed → Code → Hidden → [Head/Body End/Inline]
  
  [Setup instructions: which classes to add, what to customize]
-->

<style>
  /* CSS here — keep cursor rule at top if using custom cursor */
</style>

<!-- HTML elements if needed -->

<script>
(function() {
  // Self-executing function to avoid polluting global scope
  // Wrap in setTimeout(function() { ... }, 800) if targeting Carrd elements
  // All JS here
})();
</script>
```

Always wrap JS in an IIFE `(function() { ... })();` to avoid variable conflicts with other embeds.

## Asking the User

Before generating code, always ask:
1. What Carrd elements does this affect? (get specific IDs/classes)
2. What are the style preferences? (colors, fonts, sizes — check what they're already using)
3. Are there any elements that should be EXCLUDED?
4. Will this interact with other Claurrd skills? (If yes, reference those skills' documentation)

After generating code, always tell the user:
1. Exactly where to paste it (Embed → Code → Hidden → [placement])
2. What classes to add to which elements (copy-paste friendly)
3. What to customize in the code (clearly marked with `// CUSTOMIZE THIS` comments)
4. Any conflicts with other skills and how to resolve them