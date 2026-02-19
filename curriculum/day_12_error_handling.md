# Day 12 – Error Handling and Custom Types

## 1. Topic Overview

JavaScript has throw/catch; there is no built-in Result type. TypeScript does not enforce that functions throw or return errors in a typed way—you model that with types (e.g. Result<T, E>) or by documenting throws. This day covers typing errors, custom error classes, and patterns (try/catch, returning Result) so you handle failures explicitly instead of relying on untyped exceptions.

## 2. Concepts to Learn

- **throw and catch**: throw any value; catch receives unknown in strict code. Narrow with instanceof or type guards.
- **Custom error classes**: extend Error; set name and message; useful for instanceof and stack traces.
- **Result type**: { ok: true; value: T } | { ok: false; error: E } so callers must handle both; no hidden throws.
- **Typing catch**: catch (e) gives e: unknown; check e instanceof Error before using e.message.
- **Assertions**: assert(condition) or throw in a helper to narrow; TypeScript does not have built-in assert type narrowing for arbitrary conditions (use type guards).

## 3. Why This Topic Matters

Untyped exceptions break the type system: a function typed as () => T can throw and callers may not handle it. Result types make failure explicit in the signature. Custom errors let you discriminate and handle specific cases. In async code, unhandled rejections become process or window errors; typing and handling them consistently avoids production surprises.

## 4. TypeScript Code Examples

```ts
class AppError extends Error {
  constructor(
    message: string,
    public code: string
  ) {
    super(message);
    this.name = "AppError";
    Object.setPrototypeOf(this, AppError.prototype);
  }
}
```

```ts
type Result<T, E = Error> =
  | { ok: true; value: T }
  | { ok: false; error: E };
function parse(s: string): Result<number> {
  const n = Number(s);
  if (Number.isNaN(n)) return { ok: false, error: new Error("Invalid number") };
  return { ok: true, value: n };
}
```

```ts
try {
  await riskyOp();
} catch (e) {
  if (e instanceof AppError) {
    console.log(e.code);
  } else {
    throw e;
  }
}
```

## 5. Python vs TypeScript Comparison

| Aspect | Python | TypeScript |
|--------|--------|------------|
| Exceptions | raise, except; typed in docstrings or not | throw, catch; no type in signature |
| Custom errors | class MyError(Exception) | class MyError extends Error |
| Result type | Optional or custom Union | No built-in; define Result<T, E> |
| catch type | except E as e: e is E | catch (e): e is unknown; narrow manually |

Mental model shift: TypeScript does not track thrown types. Use Result for explicit failure paths, or document and catch with unknown and narrow. Custom classes give you instanceof and structured data.

## 6. Common Mistakes for Python Developers

- **Assuming catch (e) gives Error.** In strict mode e is unknown; use instanceof Error or a type guard before using e.message.
- **Extending Error without fixing prototype.** In some environments, set Object.setPrototypeOf(this, MyError.prototype) so instanceof works.
- **Ignoring promise rejections.** Unhandled rejections can crash or log; use try/catch in async functions or .catch() on promises.

## 7. Mini Exercises / Challenges

1. Define a custom error class with a code property. Throw it and catch it; use instanceof to narrow and log the code.
2. Write a function that returns Result<number, string> (success value or error message). Call it and handle both branches without throw.
3. In an async function, await a promise that rejects. Catch and narrow the error to your custom type or rethrow if not.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Custom error**

```ts
class CodedError extends Error {
  constructor(message: string, public code: string) {
    super(message);
    this.name = "CodedError";
  }
}
try {
  throw new CodedError("Failed", "E001");
} catch (e) {
  if (e instanceof CodedError) {
    console.log(e.code);
  }
}
```

**Exercise 2 – Result handling**

```ts
type Result<T, E = string> = { ok: true; value: T } | { ok: false; error: E };
function divide(a: number, b: number): Result<number> {
  if (b === 0) return { ok: false, error: "division by zero" };
  return { ok: true, value: a / b };
}
const r = divide(10, 2);
if (r.ok) console.log(r.value);
else console.log(r.error);
```

**Exercise 3 – async catch and narrow**

```ts
async function run() {
  try {
    await Promise.reject(new CodedError("Async fail", "E002"));
  } catch (e) {
    if (e instanceof CodedError) {
      console.log(e.code);
    } else {
      throw e;
    }
  }
}
```

## 9. Blog-Ready Explanation

Errors in TypeScript are not part of the function type. You can make failure explicit with a Result type so callers must handle both success and failure. For exceptions, use custom error classes and instanceof in catch; treat caught values as unknown and narrow. In async code, always handle rejections (try/catch or .catch()). Choosing Result vs throw is a design decision: Result keeps the type system honest; throw is simpler but invisible in the signature.
