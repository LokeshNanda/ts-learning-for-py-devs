# Day 18 – State and the DOM

## 1. Topic Overview

State is the data that drives what the user sees and how the UI behaves. In a framework-less setup, you keep state in variables or objects and manually update the DOM when state changes. This day covers a minimal pattern: single source of truth, a function that "renders" from state to DOM (or updates specific nodes), and how to avoid inconsistencies when events and async work change state.

## 2. Concepts to Learn

- **Single source of truth**: One place (variable, object) holds the current state; the DOM is derived from it, not the other way around for critical data.
- **Unidirectional flow**: User/events call actions that update state; state updates trigger a sync to the DOM (full replace or targeted update).
- **Update function**: setState(newState) or update(partial) that (1) mutates or replaces state, (2) calls render() or updateDOM() so the screen matches state.
- **Avoid reading state from the DOM**: Do not use input.value or div.textContent as the only record of state; read from your state object and write to the DOM.
- **Async**: When state changes after fetch or timer, call your update function so the DOM is refreshed.

## 3. Why This Topic Matters

Without a clear state flow, the DOM and your data drift apart: you toggle something in the UI but forget to update a variable, or you have two sources of truth that get out of sync. Frameworks enforce "state -> view"; doing it by hand once teaches the discipline. Production code keeps state explicit and derives the UI from it.

## 4. TypeScript Code Examples

```ts
interface AppState {
  count: number;
  loading: boolean;
}
let state: AppState = { count: 0, loading: false };

function setState(update: Partial<AppState>) {
  state = { ...state, ...update };
  render();
}
function render() {
  const countEl = document.getElementById("count");
  const loadEl = document.getElementById("loading");
  if (countEl) countEl.textContent = String(state.count);
  if (loadEl) loadEl.hidden = !state.loading;
}

document.querySelector("#inc")?.addEventListener("click", () => {
  setState({ count: state.count + 1 });
});
```

## 5. Python vs TypeScript Comparison

| Aspect | Python (backend) | TypeScript (browser) |
|--------|------------------|----------------------|
| State | DB, cache, request/session | In-memory variables; optionally synced to server |
| "View" | Rendered HTML per request | Live DOM; updated when state changes |
| Flow | Request -> handler -> state -> template -> response | Event -> update state -> sync to DOM |
| Consistency | Stateless or transactional | You enforce: state is source of truth, DOM follows |

Mental model shift: The DOM is a reflection of state. You do not "read the UI" to know the current count—you read state. Events and async code update state, then you update the DOM in one place so the UI never drifts.

## 6. Common Mistakes for Python Developers

- **Using the DOM as state.** Reading from inputs or divs to decide what to do next is fragile. Keep state in variables; write to the DOM in a single update path.
- **Updating state in multiple places without re-rendering.** Every state change should trigger the same sync (render/update) so you do not miss a spot.
- **Forgetting async.** After fetch or setTimeout, update state and then run your render/update so the UI reflects the new data.

## 7. Mini Exercises / Challenges

1. Build a counter: state { count: number }, a "Increment" button, and a span that shows the count. On click, update state and a single render() that sets the span text from state.
2. Add a "Reset" button that sets count to 0. Ensure the same render() is used so both buttons go through the same update path.
3. Add loading: boolean to state. When "Load" is clicked, set loading true, render(), then after a short delay set loading false and render(). Show/hide a "Loading..." message from state.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Counter with single render**

```ts
let state = { count: 0 };
function render() {
  const el = document.getElementById("count");
  if (el) el.textContent = String(state.count);
}
document.getElementById("inc")?.addEventListener("click", () => {
  state.count++;
  render();
});
```

**Exercise 2 – Reset**

```ts
document.getElementById("reset")?.addEventListener("click", () => {
  state.count = 0;
  render();
});
```

**Exercise 3 – Loading**

```ts
let state = { count: 0, loading: false };
function render() {
  const countEl = document.getElementById("count");
  const loadEl = document.getElementById("loading");
  if (countEl) countEl.textContent = String(state.count);
  if (loadEl) loadEl.hidden = !state.loading;
}
document.getElementById("load")?.addEventListener("click", async () => {
  state.loading = true;
  render();
  await new Promise((r) => setTimeout(r, 1000));
  state.loading = false;
  render();
});
```

## 9. Blog-Ready Explanation

State is the single source of truth; the DOM is a view of that state. All updates go through a single path: change state, then run a render or update function so the screen matches. Do not read from the DOM to infer state for logic—read from your state object. When you add async (fetch, timers), update state when the async work completes and call the same render so the UI stays consistent. This pattern is what frameworks automate; doing it once by hand makes the idea stick.
