---
name: carrd-custom-cursor
description: Replace the default cursor with a custom cursor on a Carrd site — pixel art, retro, themed, or any custom design. Use this skill when someone asks for a custom cursor, retro cursor, pixel cursor, themed cursor, 8-bit cursor, custom mouse pointer, or cursor effect on their Carrd site. Always read carrd-base.md first.
---

# Custom Cursor

Replaces the default browser cursor with a custom cursor sitewide. Can be a retro pixel arrow, a themed design, or any custom shape built with inline SVG.

## Before generating code, read:
- `carrd-base.md` — for Carrd DOM structure and targeting patterns

## What to ask the user:
1. What style cursor do you want? (retro pixel arrow, crosshair, custom shape, emoji-style?)
2. What colors? (e.g., black outline with white fill, all white for dark sites)
3. Should links/buttons have a different cursor than the rest of the page?
4. What size? (default: 24x32px for a pixel arrow)
5. Do you want a dark mode variant? (inverted colors when dark mode is active)

## How it works:
- CSS `cursor` property with an inline SVG `data:image/svg+xml` URL
- Applied to `*` selector with `!important` to override all elements
- SVG is built with `shape-rendering='crispEdges'` for pixel-perfect rendering
- Optional: different cursor for links/buttons, inverted cursor for dark mode

## Implementation notes:
- Use inline SVG data URI — no external files needed
- Add `shape-rendering='crispEdges'` to the SVG for pixel art cursors
- The cursor hotspot (click point) is set with x,y coordinates after the URL: `url("data:...") 0 0, auto`
- Apply to `*` with `!important` to override Carrd's default cursors
- For links: target `a, button, [onclick], input[type="submit"], .buttons a, a *, button *`
- Keep cursor SVG simple — complex SVGs can cause performance issues
- Max recommended size: 32x32px (some browsers limit cursor size)

## IMPORTANT: Cursor + Draggable conflict
- The `cursor: ... !important` on `*` will override `cursor: grab` set by the draggable skill
- This is expected — draggable containers will use the custom cursor instead of the grab cursor
- The drag functionality still works, only the visual cursor changes

## IMPORTANT: Avoid breaking CSS
- Keep the cursor rule as the FIRST rule in the `<style>` block
- Do NOT use `::marker` pseudo-element anywhere in the same stylesheet — it can crash Carrd's CSS parser
- `::before` and `::after` are safe

## Common cursor designs:

### Retro pixel arrow (Windows 3.1 style)
- Black outline, white fill, chunky pixels
- Built from individual `<rect>` elements in SVG at 1px grid, rendered at 24x32

### Crosshair
- Simple `+` shape, good for creative/design sites

### Circle dot
- Small circle with a dot in the center, minimal aesthetic

### Inverted variant for dark mode
- Same shape but swap black↔white fills
- Apply under `body.claurrd-dark *` selector

## Code structure:

```
<style>
  /* Apply to everything */
  *, a, button, [onclick], input[type="submit"], .buttons a, a *, button * {
    cursor: url("data:image/svg+xml,...") 0 0, auto !important;
  }

  /* Optional: inverted cursor for dark mode */
  body.claurrd-dark *, body.claurrd-dark a, body.claurrd-dark button {
    cursor: url("data:image/svg+xml,...inverted...") 0 0, auto !important;
  }
</style>
```

## Embed instructions:
- Embed → Code → Hidden → **Head** (so cursor loads before page renders) or **Body End**
- No classes needed — applies sitewide automatically
