---
name: carrd-mobile-menu
description: Create a responsive hamburger menu for a Carrd site that collapses navigation into a mobile-friendly menu. Use this skill when someone asks for a hamburger menu, mobile nav, responsive navigation, collapsible menu, three-line menu icon, or mobile-friendly nav on their Carrd site. Always read carrd-base.md first.
---

# Mobile Menu

Creates a hamburger menu that replaces desktop navigation with a collapsible mobile menu. Works with existing Carrd nav elements — the user builds their nav links in Carrd, this code collapses them on small screens.

## Before generating code, read:
- `carrd-base.md` — for Carrd DOM structure and targeting patterns

## What to ask the user:
1. What are your nav/menu items and where do they link?
2. At what screen width should the hamburger appear? (default: 768px)
3. What style: slide from top, slide from side, or fade in?
4. Colors: hamburger icon color, menu background, link colors?
5. Should it include a close button or close on link click?

## How it works:
- Code generates a hamburger icon (three bars) that appears only below the breakpoint
- The existing Carrd nav container (class `sticky-nav` or similar) gets hidden on mobile
- Clicking the hamburger reveals a full-screen or slide-in menu overlay
- Menu items are generated from the user's specified links
- Clicking a link closes the menu and smooth-scrolls to the section

## Implementation notes:
- The hamburger icon and mobile menu overlay are fully code-generated (not Carrd elements)
- Use CSS media query `@media (max-width: 768px)` to hide the Carrd nav and show the hamburger
- The overlay should have `z-index: 9995` to sit above everything
- Animate open/close with CSS transitions for smooth feel
- Add `overflow: hidden` to body when menu is open to prevent background scroll
- Use `pointer-events` to ensure the menu captures taps properly on mobile

## Code structure:

```
<style>
  .claurrd-burger { display: none; } /* hidden on desktop */
  @media (max-width: 768px) {
    .sticky-nav { display: none !important; } /* hide desktop nav */
    .claurrd-burger { display: block; } /* show hamburger */
  }
  .claurrd-mobile-menu { /* full overlay styles */ }
  .claurrd-mobile-menu.open { /* visible state */ }
</style>

<div class="claurrd-burger">☰</div>
<div class="claurrd-mobile-menu">
  <!-- Generated nav links -->
</div>

<script>
  // Toggle menu open/close on burger click
  // Close on link click
  // Close on outside click
</script>
```

## Embed instructions:
- Embed → Code → Hidden → Body End
- Works alongside the Sticky Nav skill
