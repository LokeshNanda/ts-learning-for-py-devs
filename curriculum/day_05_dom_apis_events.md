# Day 5 – DOM APIs and Events

## 1. Topic Overview

The DOM is the tree of nodes that represents the document. You query nodes, read and change properties, create and remove elements, and respond to events. This day goes deeper than Day 1: the main APIs (querySelector, querySelectorAll, createElement, appendChild, removeChild), event registration and removal, and event delegation so you can handle many elements with one listener.

## 2. Concepts to Learn

- **Querying**: `document.querySelector(selector)` returns the first match or null; `querySelectorAll` returns a NodeList (array-like). TypeScript types for DOM elements (HTMLElement, HTMLButtonElement, etc.).
- **Creating and mutating**: `createElement`, `textContent`, `appendChild`, `removeChild`, `replaceChildren`; avoid innerHTML when you can (XSS and performance).
- **Events**: `addEventListener(type, handler)`, `removeEventListener` (same function reference required); event object with target, currentTarget, preventDefault, stopPropagation.
- **Event delegation**: Attach one listener to a parent; use `event.target` to identify which child was acted on. Reduces listeners and works for dynamically added nodes.
- **Event phases**: Capture, target, bubble; most code uses bubble phase (default).

## 3. Why This Topic Matters

Production UIs update the DOM in response to user actions and data. Knowing the right API (querySelector vs getElementById, when to delegate) keeps code predictable and performant. Typing DOM elements in TypeScript gives you autocomplete and catches typos; understanding events prevents leaks (removing listeners when components are torn down) and incorrect propagation.

## 4. TypeScript Code Examples

```ts
// Typed queries: narrow to specific element types when you know the tag
const form = document.querySelector("form");
const input = document.querySelector('input[name="q"]') as HTMLInputElement | null;
if (input) {
  input.value = "";
  input.focus();
}

// Create and append
const div = document.createElement("div");
div.textContent = "New node";
document.getElementById("container")?.appendChild(div);
```

```ts
// Event delegation: one listener for many items
document.getElementById("list")?.addEventListener("click", (e) => {
  const item = (e.target as HTMLElement).closest("[data-id]");
  if (item) {
    console.log("Clicked item", item.getAttribute("data-id"));
  }
});
```

## 5. Python vs TypeScript Comparison

| Aspect | Python (e.g. server-side HTML) | TypeScript (browser DOM) |
|--------|---------------------------------|---------------------------|
| "DOM" | Template strings or Jinja; no live tree | Live tree in memory; mutations reflect on screen |
| Events | Request/response; no native "click" | addEventListener; event loop drives handlers |
| Querying | Parsers (BeautifulSoup, lxml) for scraping | querySelector / querySelectorAll on live document |
| State | Server state; new HTML per request | Client state; same document, mutate in place |

Mental model shift: On the server you often produce HTML as a string and send it. In the browser you work on a live tree; changes to that tree update what the user sees. Events are the input side; you mutate the DOM as the output.

## 6. Common Mistakes for Python Developers

- **Storing query results and expecting them to stay valid.** After you remove a node from the DOM, references to it can still exist in your code; re-query or null out references when removing nodes.
- **Adding many listeners per item.** For lists or repeated controls, use one parent listener and event delegation; it scales and works for dynamically added children.
- **Forgetting to remove listeners.** When you tear down a section of UI, removeEventListener so the handler does not hold references and cause leaks or double-firing.
- **Using innerHTML with user or external data.** That can inject scripts; prefer textContent or createElement and set attributes carefully.

## 7. Mini Exercises / Challenges

1. Create a list (ul/li) in HTML. From TypeScript, add a new li when a button is clicked. Use createElement and appendChild.
2. Attach a single click listener to the ul. When an li is clicked, log its text content. Use event.target and (if needed) closest to ensure you handle the li.
3. Add a "remove" button inside each li. In the delegated handler, if the click was on the remove button, remove that li from the DOM.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Add list item on button click**

```ts
const list = document.querySelector("ul");
const button = document.querySelector("button");
let index = 0;
button?.addEventListener("click", () => {
  const li = document.createElement("li");
  li.textContent = `Item ${++index}`;
  list?.appendChild(li);
});
```

**Exercise 2 – Delegated click on list**

```ts
document.querySelector("ul")?.addEventListener("click", (e) => {
  const li = (e.target as HTMLElement).closest("li");
  if (li) console.log(li.textContent);
});
```

**Exercise 3 – Remove button in delegated handler**

HTML: each li can contain `Item text <button class="remove">Remove</button>`. In the same delegated listener:

```ts
document.querySelector("ul")?.addEventListener("click", (e) => {
  const btn = (e.target as HTMLElement).closest("button.remove");
  if (btn) {
    const li = btn.closest("li");
    li?.remove();
  }
});
```

## 9. Blog-Ready Explanation

The DOM is the live representation of the page. You query it, mutate it, and listen to it. TypeScript's DOM typings make querySelector and event targets precise so you get autocomplete and type errors. Prefer createElement and textContent for dynamic content to avoid XSS; use one listener on a parent and event delegation for lists and dynamic UI so you do not attach hundreds of listeners or forget to attach them for new nodes. Events bubble by default; use the event object's target and currentTarget to know what was clicked and which element had the listener. This is the baseline before layering on frameworks.
