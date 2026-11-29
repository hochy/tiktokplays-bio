---
name: carrd-faq-accordion
description: Create an expandable/collapsible FAQ accordion for a Carrd site. Questions show by default and clicking reveals the answer. Use this skill when someone asks for an FAQ section, accordion, expandable questions, collapsible content, toggle answers, or Q&A section on their Carrd site. Always read carrd-base.md first.
---

# FAQ Accordion

Creates an accordion-style FAQ where clicking a question expands/collapses the answer. Works with existing Carrd text elements inside a container.

## Before generating code, read:
- `carrd-base.md` — for Carrd DOM structure and targeting patterns

## What to ask the user:
1. How many Q&A pairs do you have?
2. Do you want to build the questions in Carrd's editor or have the code generate them?
3. Should multiple answers be open at once, or only one at a time?
4. Style preferences: plus/minus icon, arrow icon, or no icon?
5. Colors for question background, answer background, borders?

## How it works — Two approaches:

### Approach A: Carrd-native elements (recommended)
- User builds alternating text elements inside a container with class `faq`
- Odd elements (1st, 3rd, 5th) = questions, even elements (2nd, 4th, 6th) = answers
- Code finds the `faq` container, identifies text-component children
- Wraps question/answer pairs, hides answers, adds click-to-toggle

### Approach B: Fully code-generated
- User provides Q&A content to Claude
- Code generates the entire FAQ HTML inside an Embed element
- More control over styling but content can't be edited in Carrd's visual editor

## Implementation notes:
- Target `.faq .text-component` to find Q&A elements inside the FAQ container
- Answers start with `max-height: 0; overflow: hidden; transition: max-height 0.3s ease`
- On click, set `max-height` to `scrollHeight` for smooth open animation
- Add a `+`/`−` indicator that rotates on open
- Questions should have `cursor: pointer`
- Use event delegation on the FAQ container for better performance

## Code structure:

```
<style>
  .faq-answer { max-height: 0; overflow: hidden; transition: max-height 0.3s ease; }
  .faq-answer.open { /* max-height set by JS */ }
  .faq-question { cursor: pointer; }
  .faq-question::after { content: '+'; /* rotates to × when open */ }
</style>

<script>
  // Find .faq container
  // Identify alternating Q/A text elements
  // Add click handlers to questions
  // Toggle answer visibility
</script>
```

## Embed instructions:
- Embed → Code → Hidden → Body End
- User adds class `faq` to the container holding their Q&A text elements
