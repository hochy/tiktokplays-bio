---
name: carrd-testimonial-carousel
description: Create an auto-rotating testimonial carousel or slider for a Carrd site that cycles through customer reviews and quotes. Use this skill when someone asks for a testimonial slider, review carousel, quote rotator, social proof slider, customer review carousel, or rotating testimonials on their Carrd site. Always read carrd-base.md first.
---

# Testimonial Carousel

Creates an auto-rotating slider that cycles through testimonials/reviews. Fully code-generated — user provides the testimonial content and the code builds the slider.

## Before generating code, read:
- `carrd-base.md` — for Carrd DOM structure and targeting patterns

## What to ask the user:
1. How many testimonials? What are the quotes, names, and titles/companies?
2. Should it auto-rotate? If so, how many seconds between slides? (default: 5s)
3. Should there be navigation dots, arrows, or both?
4. Should it be swipeable on mobile?
5. Style: card with shadow, minimal with quote marks, or bordered?
6. Colors, font preferences?
7. Include avatar/photo for each person? (provide image URLs)

## How it works:
- Code generates a carousel container with one slide per testimonial
- Only one slide visible at a time, others hidden
- Auto-advances on a timer with `setInterval`
- Navigation dots and/or prev/next arrows for manual control
- CSS transition for slide change (fade or slide)
- Pauses auto-rotation on hover/touch

## Implementation notes:
- Use a fade transition (simpler) or horizontal slide (flashier)
- For fade: all slides `position: absolute`, toggle `opacity` and `z-index`
- For slide: use `transform: translateX()` with transitions
- Auto-rotation: `setInterval` that calls `nextSlide()`
- Pause on hover: `clearInterval` on mouseenter, restart on mouseleave
- Touch/swipe: listen for `touchstart`/`touchend`, calculate swipe direction
- Navigation dots: one per slide, active dot gets highlighted style
- Large quote marks (`"`) as decorative element add visual polish

## Code structure:

```
<style>
  .claurrd-carousel { position: relative; overflow: hidden; max-width: 600px; margin: 0 auto; }
  .claurrd-slide { opacity: 0; transition: opacity 0.5s ease; position: absolute; }
  .claurrd-slide.active { opacity: 1; position: relative; }
  .claurrd-dots { display: flex; justify-content: center; gap: 8px; }
  .claurrd-dot { width: 8px; height: 8px; border-radius: 50%; background: #ccc; cursor: pointer; }
  .claurrd-dot.active { background: #333; }
</style>

<div class="claurrd-carousel">
  <div class="claurrd-slide active">"Quote 1" — Name 1</div>
  <div class="claurrd-slide">"Quote 2" — Name 2</div>
  <div class="claurrd-dots">
    <span class="claurrd-dot active"></span>
    <span class="claurrd-dot"></span>
  </div>
</div>

<script>
  // Auto-rotate with setInterval
  // Dot click handlers
  // Pause on hover
  // Optional: touch swipe detection
</script>
```

## Embed instructions:
- Embed → Code → **Inline** (place where the carousel should appear on the page)
- No Carrd classes needed — content is provided directly to Claude
