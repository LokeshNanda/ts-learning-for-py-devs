# Day 6 – Async and Promises

## 1. Topic Overview

The browser is single-threaded. Long-running or I/O work (network, timers) is handled asynchronously: you start an operation, register a callback, and the event loop invokes it when the result is ready. Promises are the standard abstraction for one-off async results; async/await is syntax that makes promise-based code read like synchronous code. This day connects that model to what you know from Python's asyncio.

## 2. Concepts to Learn

- **Event loop**: One thread; tasks (including promise callbacks) run in a queue. No parallel execution of your JavaScript; I/O is offloaded.
- **Promises**: Represent a value (or error) that will be available later. `new Promise((resolve, reject) => { ... })`; then/catch or async/await to consume.
- **async/await**: `async` function returns a Promise; `await` pauses the function until the promise settles and unwraps the value. Errors become rejected promises or thrown exceptions.
- **fetch**: Returns a Promise of Response; use .json() for JSON body (also async). Typing: Promise<Response>, then narrow with your response shape.
- **Error handling**: await throws on rejection; wrap in try/catch. Or use .catch() on the promise chain.

## 3. Why This Topic Matters

Every network request, timer, or file read in Node is asynchronous. Blocking the thread would freeze the UI or the server. Promises and async/await are how you structure non-blocking code; TypeScript types Promise<T> so you can express "this will eventually be a T" and avoid mixing async and sync flows by mistake.

## 4. TypeScript Code Examples

```ts
// Promise type: Promise<T>
function delay(ms: number): Promise<void> {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function fetchLabel(url: string): Promise<string> {
  const res = await fetch(url);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  const data = (await res.json()) as { label: string };
  return data.label;
}
```

```ts
// Consuming: await in async function, or .then/.catch
async function main() {
  try {
    const label = await fetchLabel("/api/config");
    console.log(label);
  } catch (e) {
    console.error(e);
  }
}
```

## 5. Python vs TypeScript Comparison

| Aspect | Python (asyncio) | TypeScript (browser/Node) |
|--------|-------------------|---------------------------|
| Async primitive | coroutine, Task | Promise |
| Syntax | async def, await | async function, await |
| Event loop | asyncio.run(), loop | Single thread; no explicit "run" in browser |
| Concurrency | async/await + Task | Promises; no threads, only interleaving |
| Typing | Coroutine[..., T], Awaitable[T] | Promise<T> |

Mental model shift: Both are single-threaded and cooperative. In Python you explicitly run the event loop; in the browser the loop is always running. Promises are the standard "future" type; async/await is syntactic sugar over them. There are no threads; parallelism is I/O overlap, not CPU parallelism.

## 6. Common Mistakes for Python Developers

- **Forgetting to await.** Calling an async function returns a Promise; if you do not await it (or return it to a caller who will), the work runs but you do not wait for the result and errors may be unhandled.
- **Blocking the thread.** Do not run synchronous heavy work in the main thread; use Web Workers for CPU-heavy tasks. await only yields at the point of the await, not during synchronous code between awaits.
- **Mixing callbacks and promises.** Prefer one style (async/await or .then) per flow; converting callback APIs to promises (e.g. util.promisify in Node) keeps things consistent.
- **Ignoring Promise types.** Type async functions as Promise<T> (or let inference do it); type fetch results so you do not treat response body as unknown.

## 7. Mini Exercises / Challenges

1. Write a function `sleep(ms: number): Promise<void>` that resolves after ms milliseconds. Use it inside an async function that logs, awaits sleep(1000), then logs again.
2. Call fetch on a public JSON API (e.g. https://api.github.com/repos/microsoft/TypeScript). Type the response (at least the parts you use) and log one field.
3. Write an async function that fetches two different URLs in parallel with Promise.all and returns both results. Type the return value.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – sleep and await**

```ts
function sleep(ms: number): Promise<void> {
  return new Promise((resolve) => setTimeout(resolve, ms));
}
async function run() {
  console.log("start");
  await sleep(1000);
  console.log("after 1s");
}
run();
```

**Exercise 2 – fetch and type response**

```ts
type Repo = { name: string; description: string | null };
async function getRepo(): Promise<Repo> {
  const res = await fetch("https://api.github.com/repos/microsoft/TypeScript");
  if (!res.ok) throw new Error(String(res.status));
  return (await res.json()) as Repo;
}
getRepo().then((r) => console.log(r.name));
```

**Exercise 3 – parallel fetch with Promise.all**

```ts
async function fetchTwo(
  url1: string,
  url2: string
): Promise<[unknown, unknown]> {
  const [a, b] = await Promise.all([fetch(url1).then((r) => r.json()), fetch(url2).then((r) => r.json())]);
  return [a, b];
}
// Or type the tuple more precisely if you know the response shapes.
```

## 9. Blog-Ready Explanation

Async in the browser and in Node is built on the same idea: do not block the single thread. Promises represent a value (or error) that will be available later. async/await lets you write sequential-looking code that actually yields at each await. TypeScript types promises as Promise<T> so you can express async contracts and avoid treating async results as synchronous. Use Promise.all for independent concurrent work; use try/catch or .catch() so rejections are handled. This is the foundation for all network and timer-based code you will write.
