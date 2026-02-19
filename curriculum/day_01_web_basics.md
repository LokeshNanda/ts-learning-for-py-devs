# Day 1 – Web Basics

## 1. Topic Overview

The browser is a different runtime from CPython. Your code does not start at a `main()` and exit; it loads with a document, attaches to events, and runs until the page is closed. This day establishes the mental model: HTML defines structure, CSS defines presentation, and TypeScript/JavaScript defines behavior. The DOM (Document Object Model) is the live, in-memory representation of the page and the primary API your code uses.

## 2. Concepts to Learn

- **HTML as structure**: Document, `head`, `body`, and where scripts run (blocking vs deferred).
- **Script inclusion**: How TypeScript/JavaScript reaches the browser (inline vs external, build step later).
- **The DOM**: Tree of nodes; elements, text, attributes; the `document` object as entry point.
- **Execution model**: No top-level "main"; code runs at load, then in response to events (clicks, timers, network).
- **Separation of concerns**: Markup (HTML), style (CSS), behavior (TS/JS) in separate layers.

## 3. Why This Topic Matters

Backend Python code is request-scoped or long-lived processes with clear entry points. Frontend code is document- and event-scoped. Misunderstanding this leads to "where do I put my startup logic?" and "why does my script run before the page is ready?" Production UIs are built on this model; tooling (Vite, webpack) only compiles and bundles—they do not change the fact that the browser loads HTML first, then runs your scripts against the DOM.

## 4. TypeScript Code Examples

```ts
// Minimal: run after the DOM is ready. In a real app you'd use DOMContentLoaded or place script at end of body.
document.addEventListener("DOMContentLoaded", () => {
  const heading = document.querySelector("h1");
  if (heading) {
    heading.textContent = "Loaded from TypeScript";
  }
});
```

```ts
// The DOM is the API. document is the root; querySelector returns the first match or null.
const btn = document.querySelector("button");
btn?.addEventListener("click", () => {
  console.log("Clicked");
});
```

## 5. Python vs TypeScript Comparison

| Aspect | Python (backend) | TypeScript (browser) |
|--------|------------------|----------------------|
| Entry point | `if __name__ == "__main__"` or framework entry | No single entry; script runs at load, then event handlers |
| Lifetime | Process runs until exit or crash | Page lifecycle; code runs until unload |
| I/O model | Request/response or async event loop | Event-driven; user and browser events drive execution |
| "State" | In-memory objects, DB, cache | DOM tree + closure-captured state |
| Where code lives | .py files, imported by interpreter | Delivered via HTML `<script>` (or bundle), executed by engine |

Mental model shift: In Python you orchestrate flow (middleware, handlers, queues). In the browser the runtime orchestrates; you register handlers and react. You do not "call" the UI—the user and the document do.

## 6. Common Mistakes for Python Developers

- **Assuming script runs "at the start" with a full DOM.** Scripts in `<head>` run before `<body>` is parsed; elements you query may not exist yet. Use `DOMContentLoaded` or place the script at the end of `body`.
- **Treating the DOM like a data structure you own.** The DOM is shared with the browser and with extensions; mutate deliberately and avoid storing critical app state only in the DOM.
- **Expecting a linear execution flow.** There is no single "main"; execution is event-driven. Avoid relying on top-level side effects that must run in a fixed order.
- **Ignoring HTML and CSS.** TypeScript cannot replace structure or style; production UIs are built from all three. Skipping the basics leads to fragile selectors and layout hacks.

## 7. Mini Exercises / Challenges

1. Create a minimal `.html` file with a `<h1>` and a `<script>` that sets the `h1`'s text when the document is ready. Run it by opening the file in the browser (file:// or a local server).
2. Add a `<button>`. From TypeScript, attach a click listener that appends a line of text to a `<div>` (e.g. "Clicked at \<timestamp\>"). Observe that state is maintained by the DOM and closures, not by a "main" loop.
3. Move the script into an external `.ts` file and reference it (after you have a build step, or use a single `.js` from compiled output). Confirm that the execution model is unchanged.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Minimal HTML and script**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Day 1</title>
</head>
<body>
  <h1>Initial</h1>
  <script>
    document.addEventListener("DOMContentLoaded", () => {
      const h1 = document.querySelector("h1");
      if (h1) h1.textContent = "Loaded from TypeScript";
    });
  </script>
</body>
</html>
```

**Exercise 2 – Button that appends to a div**

Add to the body (before the script): `<button type="button">Click</button>` and `<div id="log"></div>`. In the same script block, inside `DOMContentLoaded`:

```ts
const btn = document.querySelector("button");
const log = document.querySelector("#log");
btn?.addEventListener("click", () => {
  const line = document.createElement("p");
  line.textContent = `Clicked at ${new Date().toISOString()}`;
  log?.appendChild(line);
});
```

The log div and the closure over it hold the "state"; no global or main loop required.

**Exercise 3 – External script**

- Compile `app.ts` to `app.js` (e.g. `tsc app.ts` with a basic tsconfig), or use a single inline script that you later move.
- In the HTML, replace the inline script with `<script src="app.js" defer></script>`.
- Keep the same logic in `app.ts`: `DOMContentLoaded` and querying `document` work identically. The execution model is unchanged; only the source of the script (external file) is different.

## 9. Blog-Ready Explanation

Backend developers are used to a clear process lifecycle: the runtime starts, loads your code, handles requests or jobs, and exits. The browser flips that. There is no single entry point that "runs your app." The browser loads an HTML document, parses it into the DOM, runs any scripts in order, and then waits. From that point on, everything that happens is driven by events: user input, timers, network callbacks, or DOM mutations. Your job is to register handlers and keep the DOM and your internal state in sync.

That is why "web basics" matter before diving into frameworks. React, Vue, or Svelte all compile down to DOM updates and event listeners. If you do not understand that the document is the root, that scripts can run before the body exists, and that execution is event-driven, you will fight the framework instead of using it. Day 1 is the mental model: HTML structure, CSS presentation, TypeScript behavior, and the DOM as the live API between your code and the page.
