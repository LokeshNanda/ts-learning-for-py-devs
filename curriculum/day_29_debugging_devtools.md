# Day 29 – Debugging and DevTools

## 1. Topic Overview

Debugging TypeScript in the browser means source maps: the browser runs JavaScript but you set breakpoints and step in the original TypeScript. This day covers enabling source maps in your build, using the browser DevTools (breakpoints, watch, call stack), and debugging async and React (component state, hooks). The goal is to go from "something is wrong" to "I see the cause" without guesswork.

## 2. Concepts to Learn

- **Source maps**: Build (Vite, tsc) emits .js and .js.map so the browser maps execution back to .ts. Enable in tsconfig (sourceMap: true) and/or Vite (default on in dev). Production: decide whether to ship maps (or upload to error reporting only).
- **Breakpoints**: Set in DevTools Sources (or via debugger statement). Step over, into, out; conditional breakpoints. Inspect variables and call stack.
- **Console**: console.log with structure (objects expand); console.table for arrays of objects. Use breakpoints over log-spam when you need to inspect state repeatedly.
- **Network**: Inspect fetch requests (headers, payload, response). Use for API debugging and CORS.
- **React DevTools**: Inspect component tree, props, state, and hooks. Identify re-renders and state shape.

## 3. Why This Topic Matters

Bugs happen. Source maps and breakpoints let you stop where the bug is and see the real TypeScript and variables. Knowing how to use DevTools (and React DevTools) shortens the feedback loop. Production issues are easier to trace when you understand stack traces and can reproduce in dev with maps.

## 4. TypeScript Code Examples

```ts
// Force a breakpoint in code (remove after debugging)
function process(data: Data) {
  debugger;  // Execution pauses here if DevTools is open
  return transform(data);
}
```

```ts
// Conditional log without leaving code in production (pattern)
if (import.meta.env.DEV) {
  console.log("state", state);
}
```

## 5. Python vs TypeScript Comparison

| Aspect | Python | TypeScript (browser) |
|--------|--------|----------------------|
| Debugger | pdb, breakpoint(), IDE | DevTools, debugger statement |
| Source maps | N/A (run source directly) | .ts -> .js map for debugging |
| Stack traces | Traceback in terminal | Console or error overlay; source map resolves to .ts |
| "Print" | print() | console.log; use breakpoints for deep inspection |

Mental model shift: You debug the compiled JS, but with source maps the UI shows your .ts and the correct line. Use breakpoints to pause and inspect; use Network and React DevTools for request and component state.

## 6. Common Mistakes for Python Developers

- **Relying only on console.log.** For complex state or async flow, set a breakpoint and step; you see the full stack and all variables at once.
- **No source maps in dev.** If the browser shows only .js, enable sourceMap in tsconfig and ensure the dev server serves maps so you can set breakpoints in .ts.
- **Ignoring React DevTools.** When a component shows wrong data, inspect its props and state in React DevTools instead of adding logs everywhere.
- **Not checking Network for API bugs.** Failed or unexpected API calls show up in Network; check status, response body, and request payload.

## 7. Mini Exercises / Challenges

1. In a Vite project, enable source maps (if not already), open DevTools Sources, and set a breakpoint in a TypeScript file. Trigger the code path and confirm execution pauses in the .ts source.
2. Use the Console to evaluate an expression that uses a variable from your app (e.g. a global or a variable in scope at a breakpoint). Then use the Scope panel at a breakpoint to inspect closure variables.
3. In a React app, install React DevTools and open it. Inspect a component that has state; change state from the UI and watch the component tree and props/state update.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Breakpoint in TS**

Vite enables source maps in dev by default. In Sources, open the file under the webpack:// or similar path (your src/ folder). Click line number to set a breakpoint. Trigger the code (e.g. click a button); execution should pause with the correct .ts file and line.

**Exercise 2 – Console and Scope**

At a breakpoint, the right-hand panel shows Scope (Local, Closure, Global). Expand to see variable values. In Console you can type variable names (in scope) and run expressions; the result is shown. Use this to try different values or call functions.

**Exercise 3 – React DevTools**

Install "React Developer Tools" from the Chrome Web Store. Open it (Components tab). Select a component in the tree; the right panel shows props and state. Use the UI to cause a state update; the selected component's state should update in the panel. Use this to verify data flow and spot wrong props or state.

## 9. Blog-Ready Explanation

Debugging is reading execution: source maps map JS back to TypeScript, breakpoints pause where you choose, and DevTools show variables and stack. Use Sources and breakpoints instead of log-spam for hard bugs; use Network for API issues and React DevTools for component state. Enable source maps in development so you always debug against your real source. This is the baseline for efficient troubleshooting in production and in development.
