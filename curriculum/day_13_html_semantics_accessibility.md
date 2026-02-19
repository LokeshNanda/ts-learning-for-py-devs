# Day 13 – HTML Semantics and Accessibility

## 1. Topic Overview

HTML is not just "tags that get styled." Semantic elements (main, nav, article, section, header, footer, button, label) convey structure and purpose to browsers, assistive technologies, and your own CSS and JS. Using them correctly improves accessibility, SEO, and the maintainability of the DOM you manipulate from TypeScript.

## 2. Concepts to Learn

- **Semantic elements**: main, nav, article, section, header, footer for layout and meaning; button vs div for actions; label associated with form controls.
- **Landmarks**: Headings (h1–h6), main, nav give screen readers and tools a map of the page.
- **Accessibility basics**: alt for images; aria-label when visible text is insufficient; focus management (tab order, focus() when opening modals); sufficient color contrast.
- **Forms**: label for + id; fieldset/legend for groups; correct input types (email, number, etc.) for validation and mobile keyboards.
- **DOM from TypeScript**: querySelector on semantic tags and ARIA attributes; avoid div/span soup so your selectors and updates stay meaningful.

## 3. Why This Topic Matters

Accessibility is a requirement in many contexts and improves usability for everyone. Semantic HTML reduces the need for ARIA when used correctly and gives your TypeScript a stable, meaningful DOM to attach behavior to. Production UIs are built on a solid HTML base before layering interactivity.

## 4. TypeScript Code Examples

```ts
// Query by semantic role or landmark
const main = document.querySelector("main");
const navLinks = document.querySelectorAll("nav a");

// Form: ensure label is associated
const input = document.querySelector<HTMLInputElement>('input[name="email"]');
const label = document.querySelector("label[for='" + input?.id + "']");

// Focus trap helper (concept): move focus into modal when opened
function focusFirstFocusable(container: HTMLElement) {
  const el = container.querySelector<HTMLElement>(
    "button, [href], input, select, textarea, [tabindex]:not([tabindex='-1'])"
  );
  el?.focus();
}
```

## 5. Python vs TypeScript Comparison

| Aspect | Python (backend/templating) | TypeScript (browser) |
|--------|-----------------------------|----------------------|
| HTML output | Templates (Jinja, etc.) emit HTML strings | DOM is live; you create/update nodes |
| Semantics | Same tags; server renders once | You choose elements when creating DOM |
| Accessibility | Server can emit correct attributes | Client must maintain semantics in dynamic UI |
| Testing a11y | axe, pa11y on rendered HTML | Same; plus focus/ARIA in tests |

Mental model shift: You are not "just" rendering text—you are building a document that assistive tech and tools interpret. Semantic HTML is the contract; TypeScript adds behavior without breaking that contract.

## 6. Common Mistakes for Python Developers

- **Using div + click for everything.** Use button for actions (keyboard, focus, semantics); use links for navigation. Divs have no built-in role or keyboard behavior.
- **Skipping label association.** Always associate labels with inputs (for/id or wrapping) so screen readers and clicks work.
- **Hiding content only with CSS (display: none vs visibility/aria).** For "hidden but announced," use patterns that work with screen readers (e.g. aria-live, or off-screen positioning per guidelines).
- **Building DOM without landmarks.** Dynamically injected content should use main, nav, etc., so the page structure stays coherent.

## 7. Mini Exercises / Challenges

1. Mark up a simple page: one main, one nav with two links, a form with one labeled input and a submit button. No divs for structure where a semantic element fits.
2. From TypeScript, create a button and a div that will show a message. When the button is clicked, set the div's text and move focus to the div (e.g. tabindex="-1" and .focus() for a one-off announcement pattern).
3. Add an image to the page with a meaningful alt text. Query it from TypeScript and read the alt attribute.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Semantic markup**

```html
<nav aria-label="Main">
  <a href="/">Home</a>
  <a href="/about">About</a>
</nav>
<main>
  <form action="#" method="get">
    <label for="q">Search</label>
    <input id="q" name="q" type="search" />
    <button type="submit">Submit</button>
  </form>
</main>
```

**Exercise 2 – Focus after update**

```ts
const btn = document.querySelector("button");
const out = document.querySelector("#output");
out?.setAttribute("tabindex", "-1");
btn?.addEventListener("click", () => {
  if (out) {
    out.textContent = "Done";
    (out as HTMLElement).focus();
  }
});
```

**Exercise 3 – Alt**

```ts
const img = document.querySelector("img");
const alt = img?.getAttribute("alt") ?? "";
```

## 9. Blog-Ready Explanation

Semantic HTML is the base layer: it tells the browser and assistive technologies what each part of the page is. Your TypeScript then attaches behavior to that structure instead of inventing structure with divs. Use button for actions, label for form controls, and landmarks (main, nav) so the document makes sense. Accessibility is not an afterthought—it is built by choosing the right elements and attributes from the start. When you create or update DOM from TypeScript, keep the same semantics so the page stays coherent and usable.
