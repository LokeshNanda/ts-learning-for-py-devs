# Day 9 – Generics

## 1. Topic Overview

Generics let you parameterize types: a function or type can work over "any T" while preserving the relationship between inputs and outputs. For example, an array of T has type T[]; a function that returns the same type it receives can be typed as <T>(x: T) => T. This day covers generic functions, generic interfaces, and constraints (e.g. T extends SomeInterface) so you can write reusable, type-safe code.

## 2. Concepts to Learn

- **Generic functions**: `function identity<T>(x: T): T { return x; }`; T is inferred from the argument or given explicitly.
- **Generic interfaces and types**: `interface Box<T> { value: T }`; `type Result<T> = ...`
- **Constraints**: `function first<T extends { length: number }>(arr: T): T[0]`; T must have a length property.
- **Default type parameters**: `interface Api<T = unknown>` so callers can omit the type.
- **Use with Promise, Array, and your own types**: Express "array of T", "Promise of T", "response containing T" without losing the inner type.

## 3. Why This Topic Matters

Without generics you either repeat types for every variant or fall back to any. Generic functions and types let the compiler track that "this function returns the same type it was given" or "this container holds T and get() returns T." API layers, hooks, and utilities are typed with generics in production codebases.

## 4. TypeScript Code Examples

```ts
function first<T>(arr: T[]): T | undefined {
  return arr[0];
}
const n = first([1, 2, 3]);   // number | undefined
const s = first(["a", "b"]); // string | undefined

interface ApiResponse<T> {
  data: T;
  status: number;
}
async function fetchApi<T>(url: string): Promise<ApiResponse<T>> {
  const res = await fetch(url);
  const data = (await res.json()) as T;
  return { data, status: res.status };
}
```

```ts
function byKey<T extends object, K extends keyof T>(obj: T, key: K): T[K] {
  return obj[key];
}
```

## 5. Python vs TypeScript Comparison

| Aspect | Python | TypeScript |
|--------|--------|------------|
| Generics | TypeVar, Generic[T] | <T>, type parameters on functions/types |
| Constraints | TypeVar("T", bound=Some) | T extends Some |
| Inference | Limited; often need explicit type args | Strong; type args usually inferred from usage |
| Variance | Covariance/contravariance in typing | Invariance by default; out/in in some cases |

Mental model shift: Same idea—parameterize over a type and preserve relationships. TypeScript infers type parameters from arguments more often than Python; use constraints when you need to call methods or access properties on T.

## 6. Common Mistakes for Python Developers

- **Over-constraining T.** Only use extends when you need to use a property or method on T; otherwise let T be unconstrained.
- **Forgetting that generics are erased.** You cannot do "new T()" or "typeof T" at runtime; T is only for the type checker.
- **Mixing up type parameter and value parameter.** <T> is a type parameter; (t: T) is a value parameter whose type is T.

## 7. Mini Exercises / Challenges

1. Write a generic function wrap(x: T): { value: T } and use it with a string and with a number. Confirm the return type reflects the argument type.
2. Define a generic interface Result<T, E = string> with ok: true and value: T, or ok: false and error: E. Create a function that returns Result<number>.
3. Write a function pick<T, K extends keyof T>(obj: T, keys: K[]): Pick<T, K> that returns an object with only the listed keys (use a simple implementation and type the return).

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – wrap**

```ts
function wrap<T>(x: T): { value: T } {
  return { value: x };
}
const a = wrap("hello");  // { value: string }
const b = wrap(42);       // { value: number }
```

**Exercise 2 – Result<T, E>**

```ts
type Result<T, E = string> =
  | { ok: true; value: T }
  | { ok: false; error: E };
function parseNum(s: string): Result<number> {
  const n = Number(s);
  if (Number.isNaN(n)) return { ok: false, error: "not a number" };
  return { ok: true, value: n };
}
```

**Exercise 3 – pick**

```ts
function pick<T, K extends keyof T>(obj: T, keys: K[]): Pick<T, K> {
  const out = {} as Pick<T, K>;
  for (const k of keys) {
    out[k] = obj[k];
  }
  return out;
}
const user = { id: 1, name: "A", email: "a@b.com" };
const subset = pick(user, ["id", "name"]);  // { id: number; name: string }
```

## 9. Blog-Ready Explanation

Generics parameterize types so one definition works for many types while keeping relationships (e.g. "returns what you put in"). Use them for containers, API responses, and utilities. Constraints (T extends X) when you need to use T as more than a label. TypeScript infers type arguments from usage in most cases. Generics are erased at compile time; they do not exist at runtime.
