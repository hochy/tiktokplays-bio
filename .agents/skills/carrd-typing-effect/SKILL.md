---
name: carrd-typing-effect
description: Add a typewriter/typing animation to a Carrd site that cycles through different headlines or phrases. Use this skill when someone asks for a typing effect, typewriter animation, rotating text, text cycling, animated headline, or auto-typing text on their Carrd site. Always read carrd-base.md first.
---

# Typing Effect

Creates a typewriter animation that types out text letter by letter, pauses, deletes it, and types the next phrase. Eye-catching hero section effect.

## Before generating code, read:
- `carrd-base.md` — for Carrd DOM structure and targeting patterns

## What to ask the user:
1. What phrases should cycle? (e.g., "Build faster", "Ship sooner", "Code less")
2. Should it target an existing Carrd text element or generate its own?
3. Is there a static prefix before the typing part? (e.g., "We help you " + [typing])
4. Typing speed, delete speed, and pause duration between phrases?
5. Should the cursor blink? What color?
6. Font and color to match their site?

## How it works:
- Option A: User adds class `typing` to a Carrd text element — code replaces its content with the animation
- Option B: Code generates the typing element entirely (for Inline embed placement)
- Types one character at a time with `setTimeout`
- After completing a phrase, pauses, then deletes character by character
- Loops through the array of phrases indefinitely
- Blinking cursor via CSS animation on a `::after` pseudo-element or a span

## Implementation notes:
- Use `setTimeout` chains, not `setInterval` — easier to control variable timing
- Type speed: ~80ms per character, delete speed: ~40ms, pause at end: ~2000ms
- The cursor should be a `|` character with a CSS blink animation
- If targeting an existing Carrd element (class `typing`), save the original text as the first phrase
- Use `textContent` not `innerHTML` to set text (safer, no XSS risk)
- Monospace font works best for the typing feel but match user's preference

## Code structure:

```
<style>
  .claurrd-cursor { animation: claurrd-blink 0.8s infinite; }
  @keyframes claurrd-blink { 0%, 100% { opacity: 1; } 50% { opacity: 0; } }
</style>

<script>
  var phrases = ['Phrase 1', 'Phrase 2', 'Phrase 3'];
  var target = document.querySelector('.typing') || document.getElementById('claurrd-typing');
  var i = 0, j = 0, isDeleting = false;

  function type() {
    // Add or remove one character
    // When phrase complete, pause then delete
    // When deleted, move to next phrase
    setTimeout(type, speed);
  }
  type();
</script>
```

## Embed instructions:
- Embed → Code → Hidden → Body End (if targeting existing element with `typing` class)
- Or Embed → Code → Inline (if generating the element)
