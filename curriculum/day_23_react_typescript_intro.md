# Day 23 – React and TypeScript Introduction

## 1. Topic Overview

React is a library for building UIs: you describe the UI as a function of state (components return JSX), and React updates the DOM when state or props change. TypeScript types props, state, and event handlers so you get checking and autocomplete. This day covers setting up React with Vite, the idea of components as functions, and typing a minimal React component in TypeScript.

## 2. Concepts to Learn

- **React + Vite**: Create with npm create vite@latest -- --template react-ts. Entry is main.tsx; components are .tsx (JSX in TypeScript).
- **JSX**: Syntax that looks like HTML; compiles to React.createElement. Use className (not class), htmlFor (not for); expressions in {}.
- **Component**: Function that returns JSX. Props are the first argument; type them with an interface.
- **ReactDOM**: createRoot(document.getElementById("root")).render(<App />) mounts the tree and reacts to updates.
- **Typing**: Props interface; children: React.ReactNode when the component accepts children.

## 3. Why This Topic Matters

React is widely used; combining it with TypeScript is standard. Typing props and state catches bugs at compile time. The mental model (UI as a function of state, one-way data flow) builds on the component and state ideas from Days 17–18; React automates the "when state changes, update the DOM" part.

## 4. TypeScript Code Examples

```tsx
// App.tsx
interface AppProps {
  title: string;
}
export function App({ title }: AppProps) {
  return (
    <div>
      <h1>{title}</h1>
    </div>
  );
}
```

```tsx
// main.tsx
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { App } from "./App";
createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <App title="Hello" />
  </StrictMode>
);
```

## 5. Python vs TypeScript Comparison

| Aspect | Python (e.g. server templates) | React + TypeScript |
|--------|----------------------------------|--------------------|
| UI as function | Template with context | Component: (props) => JSX |
| "State" | Server state, new render per request | useState, etc.; React re-renders on update |
| Typing | Optional in templates | Props and state typed; JSX checked |
| DOM updates | Full page or fragment | React reconciles and patches DOM |

Mental model shift: You do not manually create or update DOM nodes. You return a description (JSX); React figures out what changed and updates the DOM. TypeScript types that description (props, state) so mistakes are caught early.

## 6. Common Mistakes for Python Developers

- **Using class instead of className.** JSX uses className for CSS class; class is reserved in JS.
- **Forgetting to type props.** Untyped props hide errors; define an interface for every component that takes props.
- **Treating JSX as a string or template.** JSX is expressions; you can use any JS expression inside {}.
- **Using innerHTML-style strings for structure.** Prefer JSX elements; avoid dangerouslySetInnerHTML unless you have a clear need and sanitize.

## 7. Mini Exercises / Challenges

1. Create a new Vite React+TS project. Replace the default App with a component that accepts a prop name: string and renders "Hello, {name}".
2. Add a second component Greeting that takes name and optional greeting (default "Hello") and renders "{greeting}, {name}". Use it from App with different props.
3. Ensure both components have typed props and that the editor shows errors if you pass the wrong type (e.g. a number for name).

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – App with name prop**

```tsx
interface AppProps {
  name: string;
}
export function App({ name }: AppProps) {
  return <h1>Hello, {name}</h1>;
}
// main.tsx: <App name="World" />
```

**Exercise 2 – Greeting with optional greeting**

```tsx
interface GreetingProps {
  name: string;
  greeting?: string;
}
export function Greeting({ name, greeting = "Hello" }: GreetingProps) {
  return <p>{greeting}, {name}</p>;
}
// In App: <Greeting name="Alice" /> and <Greeting name="Bob" greeting="Hi" />
```

**Exercise 3 – Typed props**

Passing a number for name (e.g. name={42}) should produce a TypeScript error. Fix by passing a string.

## 9. Blog-Ready Explanation

React with TypeScript means components are functions from props to JSX, with props (and later state) typed. You describe the UI; React updates the DOM. Set up with Vite's react-ts template, type every component's props, and use JSX (className, {} for expressions). This is the foundation for the next days: more components, hooks, and data fetching.
