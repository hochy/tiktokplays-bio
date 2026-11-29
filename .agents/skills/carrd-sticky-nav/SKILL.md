---
name: carrd-sticky-nav
description: Create a sticky/fixed navigation bar for a Carrd site that stays at the top of the page as visitors scroll. Use this skill when someone asks for a sticky nav, fixed header, navigation bar that follows scroll, persistent menu, or floating nav on their Carrd site. Always read carrd-base.md first.
---

# Sticky Nav

Creates a fixed navigation bar that sticks to the top of the page as visitors scroll down. Works with existing Carrd containers — the user builds their nav visually in Carrd, this code makes it stick.

## Before generating code, read:
- `carrd-base.md` — for Carrd DOM structure and targeting patterns

## What to ask the user:
1. How many nav items do you have and what do they say?
2. What sections do they link to? (Carrd section names like `#about`, `#pricing`)
3. What background color should the nav have when stuck? (or should it match the page?)
4. Should the nav have a shadow when scrolling?
5. What's the nav container's class or position on the page? (usually the first container)

## How it works:
- User adds class `sticky-nav` to their existing Carrd nav container
- Code finds that container and applies `position: fixed` on scroll
- Adds a background color and optional shadow when scrolled past the original position
- Includes smooth scroll behavior for anchor links within the nav

## Implementation notes:
- Must target both the container AND its `.wrapper .inner` for background changes
- Use `Body End` placement so the container exists when JS runs
- Add `padding-top` to body equal to nav height so content doesn't jump when nav becomes fixed
- Use `getBoundingClientRect()` to detect when to trigger the sticky behavior
- Z-index should be high (9990+) to sit above other content but below modals

## Code structure:

```
<style>
  .sticky-nav.stuck { position: fixed; top: 0; left: 0; width: 100%; z-index: 9990; }
  .sticky-nav.stuck .wrapper .inner { background: [user-color] !important; }
  /* smooth scroll for all anchor links */
  html { scroll-behavior: smooth; }
</style>

<script>
  // Find .sticky-nav, get its original offset
  // On scroll: add/remove .stuck class
  // Add padding-top to body when stuck
</script>
```

## Embed instructions:
- Embed → Code → Hidden → Body End
- User adds class `sticky-nav` to their nav container in Carrd
