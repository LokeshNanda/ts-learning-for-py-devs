# Day 8 – Unions, Literals, and Narrowing

## 1. Topic Overview

A union type (A | B) means "this value is either A or B." Literal types ("success" | "error", 1 | 2) restrict values to specific literals. To use a union safely you narrow: the compiler uses control flow (if, typeof, in, custom type guards) to infer a smaller type in each branch. This is how you model discriminated data and optional outcomes without losing type safety.

## 2. Concepts to Learn

- **Union types**: `string | number`; value can be either. Only operations allowed on both are valid without narrowing.
- **Literal types**: `type Status = "idle" | "loading" | "done"`; `const x: 42` has type 42.
- **Narrowing**: if (typeof x === "string") { ... } narrows x to string in the block; discriminated unions use a common property (e.g. kind) to narrow.
- **Type guards**: Functions that return `x is T` so the compiler narrows after a truthy return.
- **Exhaustiveness**: switch on a union and use a default that assigns to never to ensure you handled all cases.

## 3. Why This Topic Matters

APIs return different shapes (success vs error); components have discrete states. Unions and literals model that directly. Without narrowing you cannot safely access fields that exist only on one variant; with it you get autocomplete and errors when you miss a case. This is the TypeScript way to do sum types.

## 4. TypeScript Code Examples

```ts
type Result<T> = { ok: true; value: T } | { ok: false; error: string };
function unwrap<T>(r: Result<T>): T {
  if (r.ok) return r.value;
  throw new Error(r.error);
}

type Status = "idle" | "loading" | "done";
let status: Status = "idle";
status = "loading";
```

```ts
function isString(x: unknown): x is string {
  return typeof x === "string";
}
if (isString(input)) {
  console.log(input.toUpperCase());
}
```

## 5. Python vs TypeScript Comparison

| Aspect | Python | TypeScript |
|--------|--------|------------|
| Unions | Union[A, B], \| in 3.10+ | A \| B |
| Literals | Literal["a", "b"] in typing | "a" \| "b" or literal type |
| Narrowing | isinstance(), assert, match | typeof, in, control flow, type guards |
| Exhaustiveness | match + no default or assert | switch + default: const _: never = x |

Mental model shift: Both support union and literal types. TypeScript narrows based on control flow and type guard returns; you design discriminated unions (e.g. kind) so one check narrows the whole object.

## 6. Common Mistakes for Python Developers

- **Accessing variant-specific fields before narrowing.** With `x: A | B`, you cannot read a property that only A has until you narrow (e.g. if (x.kind === "a") { x.aOnly }).
- **Using type assertions instead of narrowing.** Asserting "x as A" does not change runtime; use a real check and let the compiler narrow.
- **Forgetting the else branch.** After narrowing in an if, the else branch still has the union type; handle both or use exhaustive switch.

## 7. Mini Exercises / Challenges

1. Define a union "Success | Error" where Success has data: string and Error has message: string. Write a function that takes this union and returns the string (data or message) using narrowing.
2. Use a literal union type for "small" | "medium" | "large" and a function that returns a pixel width number for each. Use a switch and add a default that assigns to never.
3. Write a type guard function isError(x: Success | Error): x is Error and use it to narrow in an if.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Success | Error**

```ts
type Success = { data: string };
type Error = { message: string };
type Result = Success | Error;
function getMessage(r: Result): string {
  if ("data" in r) return r.data;
  return r.message;
}
```

**Exercise 2 – Literal union and exhaustive switch**

```ts
type Size = "small" | "medium" | "large";
function width(s: Size): number {
  switch (s) {
    case "small": return 100;
    case "medium": return 200;
    case "large": return 400;
    default: {
      const _: never = s;
      return 0;
    }
  }
}
```

**Exercise 3 – Type guard**

```ts
type Success = { data: string };
type Err = { message: string };
type Res = Success | Err;
function isError(r: Res): r is Err {
  return "message" in r;
}
if (isError(result)) {
  console.log(result.message);
} else {
  console.log(result.data);
}
```

## 9. Blog-Ready Explanation

Unions and literal types model "one of these shapes" and "exactly these values." The compiler cannot know which variant you have until you narrow with a check. Use discriminated unions (a common tag like kind) so one comparison narrows the whole object. Type guards (functions that return x is T) encapsulate checks and keep call sites clean. Exhaustive switch with never in default catches missing cases at compile time. This is how you stay type-safe while handling multiple outcomes.
