---
name: carrd-scroll-animations
description: Add scroll-triggered animations to any element on a Carrd site. Elements fade in, slide up, slide from sides, or scale into view as visitors scroll down the page. Use this skill when someone asks for scroll animations, scroll effects, fade in on scroll, reveal on scroll, entrance animations, or scroll-triggered motion on their Carrd site. Always read carrd-base.md first.
---

# Scroll Animations

Adds CSS animations that trigger when elements scroll into the viewport. Users add a class name to any Carrd element and it animates when visible.

## Before generating code, read:
- `carrd-base.md` — for Carrd DOM structure and targeting patterns

## What to ask the user:
1. What animation types do you want? (fade-in, slide-up, slide-left, slide-right, scale-in)
2. How fast should the animations be? (default: 0.6s)
3. Should elements animate once or every time they scroll into view?
4. Do you want staggered delays for elements in a row?

## How it works:
- User adds one of these classes to any Carrd element: `fade-in`, `slide-up`, `slide-left`, `slide-right`, `scale-in`
- All animated elements start invisible (opacity: 0) with a transform offset
- IntersectionObserver watches for elements entering the viewport
- When visible, a `.visible` class is added which triggers the CSS transition
- Lightweight — no libraries, pure CSS transitions + IntersectionObserver

## Implementation notes:
- Use `IntersectionObserver` with `threshold: 0.15` (trigger when 15% visible)
- Initial state: `opacity: 0` and appropriate `transform` for each animation type
- Transition state: `opacity: 1; transform: none`
- Use `transition` not `animation` for better performance
- For staggered delays, use `transition-delay` incremented by index
- Add `will-change: opacity, transform` for GPU acceleration
- Set `once: true` option to only animate on first appearance (configurable)

## Available animation classes:
- `fade-in` — fades from transparent to visible
- `slide-up` — slides up 40px while fading in
- `slide-left` — slides in from 40px left while fading in
- `slide-right` — slides in from 40px right while fading in
- `scale-in` — scales from 0.9 to 1.0 while fading in

## Code structure:

```
<style>
  .fade-in, .slide-up, .slide-left, .slide-right, .scale-in {
    opacity: 0;
    transition: opacity 0.6s ease, transform 0.6s ease;
    will-change: opacity, transform;
  }
  .slide-up { transform: translateY(40px); }
  .slide-left { transform: translateX(-40px); }
  .slide-right { transform: translateX(40px); }
  .scale-in { transform: scale(0.9); }
  
  .fade-in.visible, .slide-up.visible, /* etc */ {
    opacity: 1;
    transform: none;
  }
</style>

<script>
  // IntersectionObserver finds all elements with animation classes
  // Adds .visible when they enter viewport
</script>
```

## Embed instructions:
- Embed → Code → Hidden → Body End
- User adds animation class names to elements via gear icon → Classes
