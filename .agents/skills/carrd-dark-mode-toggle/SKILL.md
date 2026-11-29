---
name: carrd-dark-mode-toggle
description: Add a dark mode toggle to a Carrd site that lets visitors switch between light and dark themes. Use this skill when someone asks for dark mode, light/dark toggle, theme switcher, night mode, dark theme, or color scheme toggle on their Carrd site. Always read carrd-base.md first.
---

# Dark Mode Toggle

Adds a toggle button that switches the entire Carrd site between light and dark color schemes. Remembers the visitor's preference for the session.

## Before generating code, read:
- `carrd-base.md` — for Carrd DOM structure and targeting patterns (ESPECIALLY the .wrapper .inner gotcha)

## What to ask the user:
1. What are your current light mode colors? (background, text, container backgrounds, borders)
2. What dark mode colors do you want? (or should I pick defaults?)
3. Where should the toggle button appear? (top-right corner, in the nav, floating?)
4. Toggle style: sun/moon icons, text label, switch?
5. Do you have any images (like a logo PNG) that need to invert in dark mode?
6. Are there any elements that should NOT change in dark mode? (get their class or ID)

## How it works:
- Code generates a fixed toggle button (code-generated element)
- Clicking adds/removes class `claurrd-dark` on `<body>`
- CSS overrides change colors for all site elements when `.claurrd-dark` is present
- **CRITICAL**: Container backgrounds must be changed via JS `setProperty()` because Carrd's inline styles beat CSS. The CSS handles text, links, and other elements; JS handles container `.wrapper .inner` backgrounds.
- Elements to exclude are cleaned up AFTER the main override runs
- `sessionStorage` remembers the choice

## Implementation notes (CRITICAL — learned the hard way):

### Container backgrounds require JS
CSS `!important` does NOT beat Carrd's inline styles on containers. You MUST use:
```javascript
el.style.setProperty('background', '#1e1e1e', 'important');
```
Target `.wrapper` and `.inner` inside each container, not the container itself.

### Excluding elements
CSS `:not()` selectors don't work reliably for Carrd exclusions. Instead:
1. Apply dark styles to ALL containers
2. Run a cleanup function that forces excluded elements back to transparent
```javascript
function clearFooter() {
  var footer = document.getElementById('footerid');
  if (footer) {
    footer.querySelectorAll('.wrapper, .inner').forEach(function(k) {
      k.style.setProperty('background', 'transparent', 'important');
    });
  }
}
```

### List numbers use ::before
Carrd renders list numbers with `.list-component ol > li::before` — target this for color changes.

### PNG images
Use `filter: invert(1)` on `.image-component img` to flip dark logos to white.

### CSS quirks
- `::marker` pseudo-element BREAKS Carrd's stylesheet parser — NEVER use it
- `::before` is safe to use

## What user needs to do:
- Add class `card` to containers that should get dark backgrounds
- Give excluded containers a unique ID (like `footerid`)
- Tell Claude which elements to exclude

## Code structure:

```
<style>
  /* Dark mode overrides for body, text, links */
  body.claurrd-dark { background: #111 !important; }
  body.claurrd-dark .site-wrapper, body.claurrd-dark .site-main { background: #111 !important; }
  body.claurrd-dark h1, body.claurrd-dark p, /* etc */ { color: #f0f0f0 !important; }
  body.claurrd-dark .image-component img { filter: invert(1) !important; }
  body.claurrd-dark .list-component ol > li::before { color: #f0f0f0 !important; }
  
  /* Toggle button */
  .claurrd-darkmode-btn { position: fixed; top: 12px; right: 12px; z-index: 9999; }
</style>

<button class="claurrd-darkmode-btn">☀</button>

<script>
  // Toggle: add/remove .claurrd-dark on body
  // JS: setProperty on .card .wrapper, .card .inner for backgrounds
  // JS: cleanup function for excluded elements
  // sessionStorage for persistence
</script>
```

## Embed instructions:
- Embed → Code → Hidden → Body End
- User adds class `card` to containers that should change
- User gives excluded containers an ID and tells Claude
