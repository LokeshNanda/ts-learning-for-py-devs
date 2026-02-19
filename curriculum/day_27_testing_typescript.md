# Day 27 – Testing TypeScript

## 1. Topic Overview

Testing TypeScript code means testing the compiled JavaScript with a test runner (e.g. Vitest or Jest) and optionally a DOM environment (jsdom) for components. This day covers unit tests for pure functions and modules, typing in tests, and a minimal approach to testing React components (render, query, assert) so you can add tests to a real project.

## 2. Concepts to Learn

- **Test runner**: Vitest (Vite-native) or Jest. Both run TypeScript via config; Vitest shares Vite's config. describe, it, expect.
- **Pure function tests**: Import the function, call with inputs, expect(output). TypeScript types are checked by the compiler; tests assert behavior.
- **DOM tests**: Use jsdom (or happy-dom in Vitest) so document and window exist. Render into a container, query, assert text or structure.
- **React testing**: @testing-library/react: render(component), screen.getByRole/getByText, fireEvent or userEvent. Query by role/label for accessibility-minded tests.
- **Async**: await for async code; waitFor for state updates. Type async test functions and assertions.

## 3. Why This Topic Matters

Tests lock in behavior and catch regressions. TypeScript catches type errors; tests catch logic and integration errors. Production codebases test utilities and critical UI flows. Knowing how to structure tests and type them keeps the test suite maintainable.

## 4. TypeScript Code Examples

```ts
// utils.test.ts
import { describe, it, expect } from "vitest";
import { add } from "./utils";
describe("add", () => {
  it("adds two numbers", () => {
    expect(add(1, 2)).toBe(3);
  });
});
```

```tsx
// Button.test.tsx
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { Button } from "./Button";
it("calls onClick when clicked", async () => {
  const fn = vi.fn();
  render(<Button onClick={fn}>Click</Button>);
  await userEvent.click(screen.getByRole("button", { name: /click/i }));
  expect(fn).toHaveBeenCalledTimes(1);
});
```

## 5. Python vs TypeScript Comparison

| Aspect | Python (pytest) | TypeScript (Vitest/Jest) |
|--------|----------------|---------------------------|
| Runner | pytest | Vitest, Jest |
| Assert | assert x == y | expect(x).toBe(y), etc. |
| Fixtures | @pytest.fixture | beforeEach, or helper functions |
| Async | pytest-asyncio, async def | it("...", async () => { await ... }) |
| DOM | Not in process | jsdom / happy-dom |

Mental model shift: Same idea—run code, assert outcomes. TypeScript test files are typed; mock and spy types (e.g. vi.fn()) are inferred. Use testing-library for components so tests query like users (roles, labels) instead of implementation details.

## 6. Common Mistakes for Python Developers

- **Testing implementation instead of behavior.** Prefer "user sees X" or "calling Y with Z returns W" over "internal state is X." Use getByRole and getByLabelText instead of class names or internal state.
- **Unhandled async.** If the component updates asynchronously, use waitFor or findBy* so the test waits for the update before asserting.
- **No DOM environment.** If tests use document or React DOM, configure the test environment (jsdom/happy-dom) so window and document exist.
- **Over-mocking.** Mock only boundaries (fetch, modules); test real logic when possible so refactors are safe.

## 7. Mini Exercises / Challenges

1. Write a pure function divide(a: number, b: number): number and a test that checks normal division and one that expects an error (or throw) when b is 0.
2. Add Vitest to a small TS project (or use the Vite template). Run the test. Add a test for a utility that takes an array and returns the first element (typed).
3. Write a test for a React component that renders a label and an input; assert the label text and that typing in the input updates the displayed value (controlled component).

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – divide and tests**

```ts
function divide(a: number, b: number): number {
  if (b === 0) throw new Error("division by zero");
  return a / b;
}
// test
expect(divide(10, 2)).toBe(5);
expect(() => divide(1, 0)).toThrow("division by zero");
```

**Exercise 2 – Vitest and first**

```ts
function first<T>(arr: T[]): T | undefined {
  return arr[0];
}
// test
expect(first([1, 2, 3])).toBe(1);
expect(first([])).toBeUndefined();
```

**Exercise 3 – Controlled input test**

```tsx
it("updates value when typing", async () => {
  render(<ControlledInput />);
  const input = screen.getByRole("textbox", { name: /label/i });
  await userEvent.type(input, "hello");
  expect(input).toHaveValue("hello");
});
```

## 9. Blog-Ready Explanation

Test TypeScript the same way you test any code: run units and assert results. Use Vitest or Jest with a DOM environment for code that uses document or React. Type tests normally; the compiler checks them. For React, use Testing Library and query by role/label; test behavior, not implementation. Add tests for critical paths and utilities so changes stay safe.
