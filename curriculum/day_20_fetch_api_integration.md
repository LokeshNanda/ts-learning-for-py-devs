# Day 20 – Fetch and API Integration

## 1. Topic Overview

The browser fetches data from APIs via fetch: you get a Promise of Response, then parse the body (e.g. .json()) and type the result. This day ties together async (Day 6), typing (interfaces for API responses), and error handling: typing the response shape, handling non-2xx and network errors, and keeping loading/error state in the UI (state + DOM, Day 18).

## 2. Concepts to Learn

- **fetch**: fetch(url, options) returns Promise<Response>. response.ok for 2xx; response.json() returns Promise<unknown>—assert or cast to your type.
- **Typing responses**: Define an interface for the API response; use type assertion after parsing (as ApiResponse) or validate at runtime and then narrow.
- **Error handling**: Check !response.ok and throw or return Result; catch network errors (fetch rejects). Surface errors in UI state.
- **Options**: method, headers (e.g. Content-Type: application/json), body (JSON.stringify for POST/PUT). AbortController for cancellation.
- **Integration with state**: set loading true -> fetch -> set data or error, loading false -> render().

## 3. Why This Topic Matters

Most front-ends talk to a backend API. Typing the response prevents blindly trusting the server and gives autocomplete. Handling errors and loading state keeps the UI predictable. Production code centralizes fetch (e.g. a small client module) and types all request/response shapes.

## 4. TypeScript Code Examples

```ts
interface User {
  id: number;
  name: string;
  email: string;
}
async function fetchUser(id: number): Promise<User> {
  const res = await fetch(`/api/users/${id}`);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  const data = (await res.json()) as User;
  return data;
}
```

```ts
// With loading and error state
async function loadUser() {
  setState({ loading: true, error: null });
  try {
    const user = await fetchUser(1);
    setState({ user, loading: false, error: null });
  } catch (e) {
    setState({ loading: false, error: e instanceof Error ? e.message : "Failed" });
  }
}
```

## 5. Python vs TypeScript Comparison

| Aspect | Python | TypeScript (browser) |
|--------|--------|------------------------|
| HTTP client | requests, httpx, aiohttp | fetch (built-in) |
| Async | async/await, asyncio | async/await, Promises |
| Typing response | Pydantic, TypedDict | Interface + assertion or validation |
| Errors | raise, try/except | throw, try/catch; surface in state |

Mental model shift: fetch is the built-in client; there is no requests library. You await fetch, check ok, parse body, and type the result. Errors are thrown or returned; handle them and update UI state so the user sees loading and error states.

## 6. Common Mistakes for Python Developers

- **Assuming the API always returns your type.** Type assertion (as T) is a design-time hint; validate at runtime if the API is untrusted or unstable.
- **Ignoring non-2xx.** Check response.ok or response.status and handle 4xx/5xx; otherwise you may treat error bodies as success data.
- **Not handling network failure.** fetch can reject (network error); wrap in try/catch and show a user-facing error.
- **Forgetting loading state.** Set loading true before fetch and false after (in both success and error paths) so the UI can show a spinner or disable buttons.

## 7. Mini Exercises / Challenges

1. Call a public JSON API (e.g. jsonplaceholder.typicode.com/posts/1). Type the response (at least id, title) and log it. Handle non-ok response by throwing or logging.
2. Create a small function getApi<T>(url: string): Promise<T> that fetches, checks ok, and returns res.json() as T. Use it to fetch a post and a user (different types).
3. Integrate with state: a "Load" button sets loading, fetches one post, then sets data or error and clears loading. Render loading and error in the DOM from state.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Fetch and type**

```ts
interface Post {
  id: number;
  title: string;
}
const res = await fetch("https://jsonplaceholder.typicode.com/posts/1");
if (!res.ok) throw new Error(String(res.status));
const post = (await res.json()) as Post;
console.log(post.id, post.title);
```

**Exercise 2 – getApi<T>**

```ts
async function getApi<T>(url: string): Promise<T> {
  const res = await fetch(url);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return (await res.json()) as T;
}
const post = await getApi<Post>("https://jsonplaceholder.typicode.com/posts/1");
const user = await getApi<User>("https://jsonplaceholder.typicode.com/users/1");
```

**Exercise 3 – State and DOM**

```ts
let state = { loading: false, post: null as Post | null, error: null as string | null };
function render() {
  const loadEl = document.getElementById("loading");
  const dataEl = document.getElementById("data");
  const errEl = document.getElementById("error");
  if (loadEl) loadEl.hidden = !state.loading;
  if (dataEl) dataEl.textContent = state.post ? state.post.title : "";
  if (errEl) errEl.textContent = state.error ?? "";
}
document.getElementById("load")?.addEventListener("click", async () => {
  state.loading = true;
  state.error = null;
  render();
  try {
    state.post = await getApi<Post>("https://jsonplaceholder.typicode.com/posts/1");
  } catch (e) {
    state.error = e instanceof Error ? e.message : "Failed";
  }
  state.loading = false;
  render();
});
```

## 9. Blog-Ready Explanation

fetch is the standard way to call APIs from the browser. Type the response with an interface and assert or validate after parsing. Always handle !response.ok and network errors; surface them in state and in the UI. Centralize fetch in a small API layer (e.g. getApi<T>) and keep loading and error state in sync with the DOM so the user sees clear feedback. This is the baseline for all client-server integration in the front end.
