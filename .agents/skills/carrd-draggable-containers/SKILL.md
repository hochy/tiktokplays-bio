---
name: carrd-draggable-containers
description: Make Carrd containers draggable so visitors can pick them up and move them around the page. Use this skill when someone asks for draggable elements, movable containers, drag and drop, rearrangeable sections, interactive layout, desktop-style dragging, or movable cards on their Carrd site. Always read carrd-base.md first.
---

# Draggable Containers

Makes selected Carrd containers draggable — visitors can click and drag them around the page like windows on a desktop. Works with existing Carrd containers.

## Before generating code, read:
- `carrd-base.md` — for Carrd DOM structure and targeting patterns (ESPECIALLY the pointer events section)

## What to ask the user:
1. Which containers should be draggable? All of them, or specific ones?
2. Should there be a visual indicator that they're draggable? (shadow on drag, slight scale?)
3. Should elements snap back to their original position on page refresh, or remember position?
4. Any containers that should NOT be draggable?

## How it works:
- User adds class `draggable` to containers they want moveable
- Code finds all `.draggable` elements and attaches pointer event listeners
- On pointerdown: capture the pointer, record start position
- On pointermove: update element position with `left`/`top` offsets
- On pointerup: release pointer capture, remove drag styles
- Works on both desktop (mouse) and mobile (touch)

## Implementation notes (CRITICAL):

### Use Pointer Events, not mouse/touch
```javascript
el.addEventListener('pointerdown', handler, true);
el.addEventListener('pointermove', handler, true);
el.addEventListener('pointerup', handler, true);
```
Pointer events handle both mouse and touch in one API. The `true` (capture phase) is important for reliability.

### setPointerCapture is essential
```javascript
el.setPointerCapture(e.pointerId);
```
This ensures pointermove events keep firing even if the cursor leaves the element during fast drags.

### touch-action: none
Add `el.style.touchAction = 'none'` to every draggable element. Without this, mobile browsers will scroll the page instead of dragging.

### Prevent image drag
Carrd elements may contain images. Native browser image drag will interfere:
```javascript
el.querySelectorAll('img').forEach(function(img) {
  img.addEventListener('dragstart', function(e) { e.preventDefault(); });
});
```

### stopPropagation
Add `e.preventDefault()` and `e.stopPropagation()` on all pointer events to prevent Carrd's own event handlers from interfering.

### Don't hijack links and buttons
Check if the click target is an interactive element before starting drag:
```javascript
if (e.target.closest('a, button, input, textarea, select, form')) return;
```

### Position relative
Set `el.style.position = 'relative'` on drag start so `left`/`top` offsets work. Carrd elements default to `static` positioning.

### Visual feedback
Add a shadow and slight z-index boost during drag:
```javascript
el.style.boxShadow = '4px 6px 24px rgba(0,0,0,0.25)';
el.style.zIndex = '9999';
el.style.transition = 'none'; // prevent animation during drag
```
Remove on pointerup.

### Wait for Carrd to render
Wrap everything in `setTimeout(function() { ... }, 800)` to ensure Carrd elements exist in the DOM.

## Code structure:

```
<script>
(function() {
  setTimeout(function() {
    var els = document.querySelectorAll('.draggable');

    els.forEach(function(el) {
      el.style.touchAction = 'none';
      var isDragging = false;
      var startX, startY, elX, elY;

      el.addEventListener('pointerdown', function(e) {
        if (e.target.closest('a, button, input, textarea, select, form')) return;
        isDragging = true;
        el.style.position = 'relative';
        el.setPointerCapture(e.pointerId);
        // Add drag styles
        startX = e.clientX;
        startY = e.clientY;
        elX = parseFloat(el.style.left) || 0;
        elY = parseFloat(el.style.top) || 0;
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
        if (!isDragging) return;
        isDragging = false;
        // Remove drag styles
        el.releasePointerCapture(e.pointerId);
      }, true);

      el.querySelectorAll('img').forEach(function(img) {
        img.addEventListener('dragstart', function(e) { e.preventDefault(); });
      });
    });
  }, 800);
})();
</script>
```

## Embed instructions:
- Embed → Code → Hidden → Body End
- User adds class `draggable` to containers they want moveable
