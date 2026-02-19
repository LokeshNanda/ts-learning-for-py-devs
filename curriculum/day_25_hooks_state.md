# Day 25 – Hooks and State

## 1. Topic Overview

Hooks let function components hold state and run effects. useState gives you a state value and a setter; when you call the setter, React re-renders the component with the new state. useRef holds a mutable value that does not trigger re-renders. This day focuses on typing useState and useRef and on the rules of hooks (only at top level, only in React functions).

## 2. Concepts to Learn

- **useState<T>**: [value, setValue] = useState(initial). Type T is inferred from initial or passed explicitly: useState<number>(0). Setter can take value or (prev) => newValue.
- **useRef<T>**: ref = useRef(initial). ref.current is mutable; useRef<T>(null) for DOM refs (ref.current: T | null).
- **Rules of hooks**: Call hooks only at the top level (not in conditionals or loops) and only from React function components or custom hooks. TypeScript cannot enforce this; discipline matters.
- **Updating state**: Never mutate state directly; pass a new value or a function that returns the new value. React compares by reference for objects/arrays.
- **Custom hooks**: Functions that call other hooks; name them useX. Return state and handlers; type the return value.

## 3. Why This Topic Matters

State is what makes components interactive. useState is the primary way to hold component-local state; useRef is for DOM references and mutable values that should not cause re-renders. Typing them correctly avoids null and type errors. Custom hooks encapsulate stateful logic for reuse.

## 4. TypeScript Code Examples

```tsx
function Counter() {
  const [count, setCount] = useState(0);
  return (
    <div>
      <span>{count}</span>
      <button onClick={() => setCount((c) => c + 1)}>+</button>
    </div>
  );
}
```

```tsx
function InputWithFocus() {
  const inputRef = useRef<HTMLInputElement>(null);
  const focus = () => inputRef.current?.focus();
  return (
    <>
      <input ref={inputRef} />
      <button onClick={focus}>Focus</button>
    </>
  );
}
```

```tsx
function useToggle(initial = false): [boolean, () => void] {
  const [value, setValue] = useState(initial);
  const toggle = () => setValue((v) => !v);
  return [value, toggle];
}
```

## 5. Python vs TypeScript Comparison

| Aspect | Python | React hooks |
|--------|--------|-------------|
| State in functions | Closure or nonlocal; no built-in "re-run" | useState causes re-render with new value |
| "Ref" | Mutable object in closure | useRef: mutable .current, no re-render |
| Rules | N/A | Hooks at top level only |
| Typing | Type hints for state vars | useState<T>, useRef<T> |

Mental model shift: Each render is a new function call; state is preserved by React between renders. Setting state schedules a re-render with the new value. Refs are for values that must persist but should not trigger renders (e.g. DOM node, timer id).

## 6. Common Mistakes for Python Developers

- **Mutating state.** setState(obj) with a mutated object can be missed by React (same reference). Always pass a new object or use the functional updater.
- **Using ref for values that should drive UI.** If it affects what you render, it should be state. Refs are for non-UI persistence (DOM, ids, previous value for comparison).
- **Calling hooks conditionally.** Do not put useState or useEffect inside if/loop; the order of hooks must be the same every render.
- **Wrong useRef type for DOM.** useRef<HTMLInputElement>(null) so ref.current is typed; then assign to the element's ref prop.

## 7. Mini Exercises / Challenges

1. Build a component with useState for a string (e.g. input value). Controlled input: value={state} and onChange updates state.
2. Build a component that uses useRef<HTMLInputElement>(null) and a button that focuses the input when clicked.
3. Write a custom hook useCounter(initial: number) that returns [number, () => void, () => void] (value, increment, decrement). Use it in a component.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Controlled input**

```tsx
function TextField() {
  const [value, setValue] = useState("");
  return (
    <input
      value={value}
      onChange={(e) => setValue(e.target.value)}
    />
  );
}
```

**Exercise 2 – Focus with ref**

```tsx
function FocusInput() {
  const ref = useRef<HTMLInputElement>(null);
  return (
    <>
      <input ref={ref} />
      <button type="button" onClick={() => ref.current?.focus()}>
        Focus
      </button>
    </>
  );
}
```

**Exercise 3 – useCounter**

```tsx
function useCounter(initial: number): [number, () => void, () => void] {
  const [count, setCount] = useState(initial);
  const inc = () => setCount((c) => c + 1);
  const dec = () => setCount((c) => c - 1);
  return [count, inc, dec];
}
function Counter() {
  const [count, inc, dec] = useCounter(0);
  return (
    <div>
      <button onClick={dec}>-</button>
      <span>{count}</span>
      <button onClick={inc}>+</button>
    </div>
  );
}
```

## 9. Blog-Ready Explanation

useState holds component state and triggers re-renders when updated; useRef holds mutable values that do not. Type both with the value type (and useRef<HTMLElement>(null) for DOM refs). Never mutate state; pass new values or use the functional updater. Custom hooks encapsulate stateful logic and return whatever the component needs. Hooks must run in the same order every render—no conditionals or loops around hook calls.
