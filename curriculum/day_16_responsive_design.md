# Day 16 – Responsive Design and Media Queries

## 1. Topic Overview

Responsive design adapts layout and sometimes content to viewport size. The main tools are viewport meta tag, fluid units (rem, %, vw/vh), and media queries. TypeScript can participate by reading matchMedia, toggling classes, or conditionally rendering, but most responsive behavior should live in CSS. This day covers the viewport, media queries, and when to involve JS.

## 2. Concepts to Learn

- **Viewport**: <meta name="viewport" content="width=device-width, initial-scale=1"> so mobile browsers do not scale down the page.
- **Media queries**: @media (min-width: 600px) { ... }; use for breakpoints (layout, typography, visibility). Prefer min-width (mobile-first) or max-width as needed.
- **Units**: rem for typography and spacing (respects user font size); % and fr for flexible layout; avoid px for layout when you want fluid behavior.
- **matchMedia**: window.matchMedia("(min-width: 600px)") returns a MediaQueryList; use .matches and addListener for JS that reacts to breakpoints (e.g. enable/disable behavior).
- **When to use JS**: Prefer CSS for layout and visibility. Use JS for behavior that truly differs by breakpoint (e.g. different event handling, loading different data).

## 3. Why This Topic Matters

Users have different screen sizes. CSS media queries handle most adaptation; TypeScript handles state and behavior. Knowing where the boundary is (CSS vs JS) keeps code simple and avoids duplicating breakpoint logic. matchMedia is the standard way to align JS with CSS breakpoints when you must.

## 4. TypeScript Code Examples

```ts
// React to breakpoint in JS (e.g. enable swipe only on small screens)
const isNarrow = window.matchMedia("(max-width: 768px)");
function setupBehavior() {
  if (isNarrow.matches) {
    enableSwipe();
  } else {
    disableSwipe();
  }
}
isNarrow.addEventListener("change", setupBehavior);
```

```ts
// Optional: set a data attribute or class for "mobile" so CSS and JS can share
const mq = window.matchMedia("(max-width: 768px)");
document.documentElement.classList.toggle("is-mobile", mq.matches);
mq.addEventListener("change", (e) => {
  document.documentElement.classList.toggle("is-mobile", e.matches);
});
```

## 5. Python vs TypeScript Comparison

| Aspect | Python (backend) | TypeScript (browser) |
|--------|------------------|----------------------|
| "Responsive" | Often separate mobile template or API | Single DOM; CSS and sometimes JS adapt |
| Breakpoints | N/A in backend | CSS @media; JS via matchMedia |
| Viewport | Not applicable | Meta viewport + CSS units |

Mental model shift: The server often does not know the final viewport. The browser has the viewport; CSS media queries and (when needed) matchMedia in TypeScript react to it. Keep layout and visibility in CSS; use JS only when behavior must change by breakpoint.

## 6. Common Mistakes for Python Developers

- **Implementing breakpoints only in JS.** Layout and show/hide should be in CSS; duplicating breakpoint values in TS leads to drift and complexity.
- **Using px for everything.** Use rem for font sizes and spacing so the layout respects user preferences; use % or fr for flexible widths.
- **Ignoring the viewport meta tag.** Without it, mobile browsers may render a zoomed-out desktop width; always set width=device-width for responsive pages.
- **Overusing matchMedia.** Prefer CSS for layout; use matchMedia when you have a clear need (e.g. different event model, conditional feature).

## 7. Mini Exercises / Challenges

1. Add a viewport meta tag to an HTML file. Write two CSS rules: one default (stack blocks vertically), one inside @media (min-width: 600px) that shows two columns. Resize the window and confirm the switch.
2. From TypeScript, use matchMedia("(min-width: 600px)") and log "narrow" or "wide" on load and when the media query change event fires.
3. Add a class to the root element when the viewport is narrow (e.g. "narrow-view") and write a CSS rule that only applies when that class is present (e.g. smaller font). Verify with resize.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Viewport and media query**

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

```css
.section { display: block; }
@media (min-width: 600px) {
  .sections { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; }
}
```

**Exercise 2 – matchMedia and change**

```ts
const mq = window.matchMedia("(min-width: 600px)");
function log() {
  console.log(mq.matches ? "wide" : "narrow");
}
log();
mq.addEventListener("change", log);
```

**Exercise 3 – Class on root**

```ts
const mq = window.matchMedia("(max-width: 599px)");
document.documentElement.classList.toggle("narrow-view", mq.matches);
mq.addEventListener("change", (e) => {
  document.documentElement.classList.toggle("narrow-view", e.matches);
});
```

```css
.narrow-view body { font-size: 0.9rem; }
```

## 9. Blog-Ready Explanation

Responsive design is driven by CSS: viewport meta, fluid units, and media queries. TypeScript can sync with breakpoints via matchMedia when behavior must change (e.g. touch vs mouse). Keep breakpoint values in one place (CSS); if JS must react, use the same query string in matchMedia. Prefer mobile-first min-width queries and rem for scalability and accessibility. The goal is one codebase that adapts to viewport and user settings, not separate mobile and desktop implementations.
