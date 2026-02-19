# Day 14 – CSS Fundamentals for Component UIs

## 1. Topic Overview

CSS controls layout, spacing, and appearance. As a TypeScript-focused developer you will toggle classes, set inline styles from state, and structure markup so CSS can target it. This day covers selectors (including class and attribute), specificity, the box model, and how to hook CSS to the DOM you build from TypeScript (classes as state, BEM-like naming, avoiding inline style for layout).

## 2. Concepts to Learn

- **Selectors**: element, .class, #id, [attr], descendant/child/combinators. Use classes for "state" and "variant" so TypeScript can add/remove a single class to change appearance.
- **Specificity**: Inline style > id > class > element. Prefer classes so you can override predictably and avoid !important.
- **Box model**: content, padding, border, margin; box-sizing: border-box so width includes padding.
- **Connecting TS and CSS**: element.className = "btn btn--primary"; classList.add/remove/toggle for state (e.g. is-open, is-loading).
- **Variables (custom properties)**: --color-primary: blue; use in CSS and optionally set from TypeScript (element.style.setProperty("--value", x)).

## 3. Why This Topic Matters

UI state (loading, error, expanded) is often reflected by CSS classes. TypeScript updates the DOM; CSS defines what those updates look like. Knowing how to name and toggle classes keeps behavior and style in sync. Inline styles from TS are appropriate for dynamic values (position, size from data); static and responsive design belong in CSS.

## 4. TypeScript Code Examples

```ts
// Toggle a state class
const panel = document.querySelector(".panel");
function setOpen(open: boolean) {
  panel?.classList.toggle("is-open", open);
}

// Set a CSS variable from TS (e.g. for dynamic values)
const slider = document.querySelector(".slider");
slider?.style.setProperty("--value", String(percent));
```

```css
/* Panel closed by default; open when .is-open is present */
.panel { max-height: 0; overflow: hidden; }
.panel.is-open { max-height: 100vh; }
```

## 5. Python vs TypeScript Comparison

| Aspect | Python (templating/CSS) | TypeScript (browser) |
|--------|------------------------|----------------------|
| Applying styles | Template may emit class names | TS sets className, classList, or style |
| State and style | Server may render different classes per request | Client toggles classes on interaction |
| CSS pipeline | Often separate (Sass, build) | Same; TS only touches DOM/classes |
| Theming | CSS vars or build-time theme | CSS vars; TS can set vars at runtime |

Mental model shift: You do not "call" CSS from TypeScript. You change the DOM (classes, attributes, sometimes inline style); CSS rules then apply based on selectors. Your job is to keep a clear contract (e.g. "is-active means highlighted") and avoid fighting specificity.

## 6. Common Mistakes for Python Developers

- **Putting all styling in inline style.** Inline style has high specificity and does not benefit from media queries or reuse; use it only for truly dynamic values (e.g. from data). Use classes for look and state.
- **Overusing id for styling.** Ids are for one-off targets (e.g. for="id"); use classes for repeatable and state-driven styles.
- **Forgetting box-sizing.** Default content-box makes width exclude padding; use border-box (or a reset) so layout math is predictable.
- **Toggling inline style strings from TS.** Prefer classList.add/remove so all variants live in CSS and are easier to change.

## 7. Mini Exercises / Challenges

1. Create a button and a div. In CSS, define .hidden { display: none }. From TypeScript, toggle .hidden on the div when the button is clicked.
2. Add a class .card and style it (border, padding, border-radius). Create a card element from TypeScript (createElement, set className, append) and append it to the page.
3. Define a CSS variable --accent. Use it for a background color. From TypeScript, set --accent on a container to a different color (e.g. document.documentElement.style.setProperty).

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Toggle .hidden**

```css
.hidden { display: none; }
```

```ts
const btn = document.querySelector("button");
const div = document.querySelector("#box");
btn?.addEventListener("click", () => div?.classList.toggle("hidden"));
```

**Exercise 2 – Card from TS**

```css
.card {
  border: 1px solid #ccc;
  padding: 1rem;
  border-radius: 8px;
}
```

```ts
const card = document.createElement("div");
card.className = "card";
card.textContent = "Card content";
document.body.appendChild(card);
```

**Exercise 3 – CSS variable from TS**

```css
.container { background: var(--accent, #333); }
```

```ts
document.documentElement.style.setProperty("--accent", "steelblue");
```

## 9. Blog-Ready Explanation

CSS defines how the DOM looks; TypeScript defines structure and behavior. The link is the DOM: classes and attributes. Use classes for states (is-open, is-loading) and variants (btn--primary) so one classList toggle changes appearance without touching CSS from TS. Reserve inline style for values that truly come from data. CSS variables let you theme or adjust values from TypeScript when needed. Keep selectors simple and specificity low so overrides stay predictable.
