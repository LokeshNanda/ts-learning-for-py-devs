# Day 4 – Functions and Execution Context

## 1. Topic Overview

In JavaScript and TypeScript, functions are first-class: they can be stored in variables, passed as arguments, and returned. How a function is invoked determines the value of `this` inside it—a concept that has no direct parallel in Python. This day covers function types, arrow functions (which do not bind their own `this`), and when that matters in real code (e.g. DOM callbacks, class methods).

## 2. Concepts to Learn

- **First-class functions**: Functions are values; type them as `(arg: T) => R` or `(arg: T) => R` for callbacks.
- **this**: Determined by call site, not definition. In a method call `obj.f()`, `this` is `obj`; in a bare `f()`, `this` is undefined (strict) or the global object.
- **Arrow functions**: `() => expr` do not have their own `this`; they close over the enclosing scope's `this`. Use them for callbacks when you want lexical `this`.
- **Function declarations vs expressions**: Hoisting and block-scoping differences; both are typed the same way in TypeScript.
- **Overloads**: TypeScript allows multiple call signatures for one implementation (useful for APIs that accept different argument shapes).

## 3. Why This Topic Matters

Event handlers and callbacks are ubiquitous in the browser. Passing a method as a callback (e.g. `element.addEventListener("click", this.handleClick)`) loses the intended `this` unless you bind it or use an arrow function. Misunderstanding `this` leads to "undefined is not an object" and subtle bugs. TypeScript types function signatures so you can express callback shapes and catch arity/type mistakes.

## 4. TypeScript Code Examples

```ts
// Function type: (params) => returnType
function repeat(fn: (n: number) => void, times: number): void {
  for (let i = 0; i < times; i++) fn(i);
}

// Arrow function: no own this, captures surrounding this
class Counter {
  count = 0;
  tick = () => {
    this.count++;
    console.log(this.count);
  };
}
const c = new Counter();
document.querySelector("button")?.addEventListener("click", c.tick);  // this is c
```

```ts
// If tick were a method, this would be wrong at call time:
// addEventListener("click", c.tick)  -> inside tick, this might be the element
// So use arrow class field for callbacks that need instance this
```

## 5. Python vs TypeScript Comparison

| Aspect | Python | TypeScript |
|--------|--------|------------|
| Functions as values | Yes; Callable, functions are objects | Yes; functions are objects, typed as (args) => R |
| "this" / self | Explicit `self` as first parameter; always passed correctly when calling method | `this` is implicit; determined by how function is called, not where it is defined |
| Binding | Method always bound to instance when called as obj.method() | Method reference (obj.method) can lose this when passed as callback |
| Lambdas | Single expression only | Arrow functions: full body or expression, no own this |

Mental model shift: In Python, `self` is just the first argument; the language ensures method calls pass the instance. In JavaScript, `this` is set by the caller (implicitly or via call/apply/bind). When you pass a method as a callback, the caller is not your object—so `this` is wrong unless you use an arrow or bind.

## 6. Common Mistakes for Python Developers

- **Assuming methods keep "self".** Passing `this.handleClick` to addEventListener means the handler runs with `this` set to the element, not your instance. Use `this.handleClick.bind(this)` or an arrow class field.
- **Using arrow functions for methods that need to be overridden.** Arrow class fields are one per instance and are not on the prototype; if subclasses must override, use a normal method and bind where you pass it.
- **Ignoring function types.** Typing callbacks as `(x: number) => void` instead of `Function` or any catches wrong arguments and return use at compile time.

## 7. Mini Exercises / Challenges

1. Write a function `map(arr, fn)` that takes an array of numbers and a function `(n: number) => number`, and returns the array of results. Type the callback explicitly.
2. Create a small class with a numeric property and a method that logs it. Pass that method to `setTimeout` and see what happens to `this`. Fix it with an arrow class field or bind.
3. Type a callback that receives an event: `(e: Event) => void`. Use it as a click listener and confirm the parameter is typed (e.g. e.target).

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – map with typed callback**

```ts
function map(arr: number[], fn: (n: number) => number): number[] {
  return arr.map(fn);
}
console.log(map([1, 2, 3], (n) => n * 2));  // [2, 4, 6]
```

**Exercise 2 – this in setTimeout**

```ts
class Logger {
  value = 42;
  log = () => {
    console.log(this.value);
  };
}
const logger = new Logger();
setTimeout(logger.log, 100);  // 42, because log is arrow and captures logger as this
// If log were log() { console.log(this.value); }, this would be global/undefined in strict mode.
```

**Exercise 3 – Event callback type**

```ts
const handler: (e: Event) => void = (e) => {
  console.log((e.target as HTMLElement).tagName);
};
document.querySelector("button")?.addEventListener("click", handler);
```

## 9. Blog-Ready Explanation

Functions in TypeScript are values with types: you describe their parameters and return type so the compiler can check call sites and implementations. The main behavioral gotcha is `this`: it is set by how the function is called, not where it is defined. When you pass a method as a callback (DOM, setTimeout, promise then), use an arrow function or bind so the correct object is available. TypeScript does not change JavaScript's this semantics—it only types them. Getting both the types and the binding right is what makes event-driven and callback-heavy code reliable.
