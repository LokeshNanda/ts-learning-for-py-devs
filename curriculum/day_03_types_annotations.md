# Day 3 – Types and Type Annotations

## 1. Topic Overview

TypeScript adds static types on top of JavaScript. Types are checked at compile time and erased in the emitted JavaScript; they do not exist at runtime. This day focuses on primitives, type annotations, and inference—how the compiler knows what shape a value has and how that differs from Python's optional typing and runtime behavior.

## 2. Concepts to Learn

- **Primitives**: `string`, `number`, `boolean`, `null`, `undefined`; also `symbol` and `bigint` when needed.
- **Annotations**: `let x: string = "hello"`; annotations are optional when the compiler can infer.
- **Inference**: TypeScript infers types from initializers and return statements; prefer inference and annotate where it helps (public APIs, boundaries).
- **noImplicitAny**: With strict mode, untyped parameters and ambiguous expressions become errors; use explicit types or inference instead of `any`.
- **Erasure**: Compiled output has no type information; you cannot use types for runtime logic (no "if (typeof x === TypeString)" from TypeScript types).

## 3. Why This Topic Matters

Types catch mismatches before code runs: wrong argument types, missing properties, typos in keys. In Python you rely on mypy/pyright or runtime; in TypeScript the compiler is the primary guard. Understanding inference versus annotation helps you write less noise and keep types at boundaries (function signatures, API responses) where they document and enforce contracts.

## 4. TypeScript Code Examples

```ts
// Inference: no annotation needed
const name = "Alice";           // string
const count = 10;               // number
const active = true;            // boolean

// Annotation when inference is insufficient or you want a contract
function greet(name: string): string {
  return `Hello, ${name}`;
}

// Primitives and null/undefined (strict null checks matter)
let value: string | null = "ok";
value = null;  // allowed
```

```ts
// Avoid any; use unknown for "value from outside" then narrow
function parse(input: unknown): number {
  if (typeof input === "number") return input;
  if (typeof input === "string") return Number(input);
  throw new Error("Unexpected type");
}
```

## 5. Python vs TypeScript Comparison

| Aspect | Python | TypeScript |
|--------|--------|------------|
| When types are checked | Optional; mypy/pyright at dev/CI | Always at compile time (tsc or bundler) |
| Runtime types | Types exist at runtime (type(x), annotations) | Types are erased; only JavaScript remains |
| Inference | Limited (type hints often required) | Strong; annotate at boundaries |
| None / null | None is a value | null and undefined are distinct; strict null checks |
| Any | Any escapes typing | any escapes typing; prefer unknown and narrow |

Mental model shift: In Python, type hints are documentation plus optional static check. In TypeScript, types are mandatory for the compiler (unless you use any) and never appear in the running program. You design for the compiler, not for runtime introspection.

## 6. Common Mistakes for Python Developers

- **Using types at runtime.** You cannot do `if (x instanceof SomeType)` with TypeScript-only types; they are erased. Use runtime checks (typeof, in, custom guards) and narrow types.
- **Over-annotating.** Let inference do the work for locals and returns; annotate function parameters and return types where they serve as contracts.
- **Reaching for any.** Suppressing errors with any hides bugs. Use unknown and type guards, or narrow with typeof/instanceof.
- **Ignoring strict null checks.** With strict, undefined and null are not assignable to other types unless you union them; that prevents a large class of runtime errors.

## 7. Mini Exercises / Challenges

1. Write a function that takes a `string` and a `number` and returns a string. Omit the return type and confirm inference; then add an explicit return type. Intentionally break the return type and see the error.
2. Declare a variable with type `string | null`. Assign a string, then null. Try assigning it to a variable typed only as `string` and observe the error (strict null checks).
3. Use a parameter typed as `unknown`. Inside the function, use typeof checks to narrow to string or number and return a number; call it with a string and with an object and verify behavior.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Return type inference and annotation**

```ts
function concat(label: string, n: number): string {
  return `${label}: ${n}`;
}
// Return type inferred as string if omitted. Change to return 123 and tsc will error if return type is string.
```

**Exercise 2 – string | null**

```ts
let s: string | null = "hello";
s = null;
let t: string = s;  // Error: Type 'null' is not assignable to type 'string'.
// Fix: only assign s to t when s is not null (e.g. if (s !== null) t = s; or t = s ?? "")
```

**Exercise 3 – unknown and narrowing**

```ts
function toNumber(input: unknown): number {
  if (typeof input === "number") return input;
  if (typeof input === "string") return Number(input);
  throw new Error("Expected string or number");
}
console.log(toNumber("42"));   // 42
console.log(toNumber(42));     // 42
// toNumber({}) would throw; type-safe at compile time and safe at runtime via guard.
```

## 9. Blog-Ready Explanation

TypeScript's type system is static and erased. You annotate (or let the compiler infer) so that invalid operations are caught before the code runs. Primitives and strict null checks give you a baseline; inference keeps boilerplate low. The mental shift from Python is that types are not runtime values—they are a design-time layer that disappears in the output. Use them at boundaries (APIs, event payloads, config) and let inference handle the rest. Avoid any; use unknown and narrow when you do not know the shape upfront.
