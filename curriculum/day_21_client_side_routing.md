# Day 21 – Client-Side Routing Concepts

## 1. Topic Overview

In a single-page app, "routing" means mapping the current URL (path, query, hash) to which view to show and updating the DOM without a full page load. The browser provides location (pathname, search, hash) and history (pushState, replaceState, popstate). This day covers the concepts: read the URL, match to a route, render the corresponding component or content, and update the URL when the user navigates in-app.

## 2. Concepts to Learn

- **URL parts**: window.location.pathname, .search, .hash; use them to decide "which page."
- **History API**: history.pushState(state, title, url) and replaceState change the URL without reload; popstate fires when the user goes back/forward.
- **Route matching**: Simple: pathname === "/about". Or split pathname and match segments; or a small table of path -> handler.
- **Rendering**: One "router" or "app" function that reads location, picks a view, and updates a container (e.g. replaceChildren with the result of a component).
- **Links**: Use <a href="/path">; on click, preventDefault(), pushState, then run your router so the same app handles navigation without reload.

## 3. Why This Topic Matters

SPAs need to show different content for different URLs (e.g. /, /users, /users/1) and support back/forward and bookmarking. You can build a minimal router with location and history; frameworks (React Router, etc.) wrap this. Understanding the underlying API makes framework routing and debugging easier.

## 4. TypeScript Code Examples

```ts
type Route = (params: Record<string, string>) => HTMLElement;
const routes: Record<string, Route> = {
  "/": () => {
    const el = document.createElement("div");
    el.textContent = "Home";
    return el;
  },
  "/about": () => {
    const el = document.createElement("div");
    el.textContent = "About";
    return el;
  },
};

function getRoute(): string {
  return window.location.pathname || "/";
}
function render() {
  const path = getRoute();
  const fn = routes[path] ?? (() => {
    const el = document.createElement("div");
    el.textContent = "Not found";
    return el;
  });
  const container = document.getElementById("app");
  if (container) {
    container.replaceChildren(fn({}));
  }
}
window.addEventListener("popstate", render);
document.addEventListener("click", (e) => {
  const a = (e.target as HTMLElement).closest("a[href^='/']");
  if (a && a.host === location.host) {
    e.preventDefault();
    history.pushState(null, "", a.getAttribute("href") ?? "/");
    render();
  }
});
render();
```

## 5. Python vs TypeScript Comparison

| Aspect | Python (backend) | TypeScript (browser) |
|--------|------------------|----------------------|
| Routing | Framework routes (Flask, FastAPI): path -> handler | pathname -> view; you implement or use a lib |
| URL | request.path, request.args | location.pathname, location.search |
| "Navigate" | Redirect response, new request | pushState + re-render; no server round-trip |
| Back/forward | New request | popstate; you re-render from location |

Mental model shift: The server does not see in-app navigations; the client changes the URL with history and re-renders. The server only sees the initial request (and any API or full reload). Routing is "if pathname is X, show Y."

## 6. Common Mistakes for Python Developers

- **Expecting every URL change to hit the server.** pushState/replaceState do not trigger a request; you must call your render/router yourself after changing the URL.
- **Using full page links for in-app routes.** Use preventDefault on same-origin links and pushState + render so the SPA stays in control.
- **Ignoring popstate.** When the user clicks back/forward, the URL changes but your code does not run unless you listen for popstate and re-render.

## 7. Mini Exercises / Challenges

1. Implement a minimal router: routes "/" and "/about" each render a different div (e.g. "Home" / "About"). On load, read pathname and render into #app. Manually change the URL (pushState) and call render(); verify the content updates.
2. Add link elements for Home and About. On click (same-origin), preventDefault, pushState with the link's href, and render.
3. Add a popstate listener that calls render(). Use the browser back/forward and confirm the view updates.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Minimal router**

```ts
const routes: Record<string, () => HTMLElement> = {
  "/": () => { const d = document.createElement("div"); d.textContent = "Home"; return d; },
  "/about": () => { const d = document.createElement("div"); d.textContent = "About"; return d; },
};
function render() {
  const path = location.pathname || "/";
  const fn = routes[path] ?? (() => { const d = document.createElement("div"); d.textContent = "404"; return d; });
  document.getElementById("app")?.replaceChildren(fn());
}
render();
history.pushState(null, "", "/about");
render();
```

**Exercise 2 – Link handling**

```ts
document.addEventListener("click", (e) => {
  const a = (e.target as HTMLElement).closest("a[href^='/']");
  if (a && a.host === location.host) {
    e.preventDefault();
    history.pushState(null, "", a.getAttribute("href") ?? "/");
    render();
  }
});
```

**Exercise 3 – popstate**

```ts
window.addEventListener("popstate", () => render());
```

## 9. Blog-Ready Explanation

Client-side routing means mapping the URL to the current view and updating the DOM without a full load. Use location.pathname (and search/hash if needed) to decide what to show; use history.pushState/replaceState when the user navigates in-app; use popstate to re-render when they use back/forward. Intercept same-origin link clicks, prevent default, pushState, and re-render. This is the core of SPA routing; frameworks add nested routes, params, and guards on top.
