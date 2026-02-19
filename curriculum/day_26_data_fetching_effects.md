# Day 26 – Data Fetching and Effects

## 1. Topic Overview

useEffect runs side effects after render: fetch data, subscribe to something, or touch the DOM. You specify a dependency array so the effect runs when those values change (or once if []). This day covers typing async effects, loading and error state, and cleanup (e.g. aborting fetch or unsubscribing) so data fetching in React is correct and safe.

## 2. Concepts to Learn

- **useEffect**: useEffect(() => { ... }, [deps]). Runs after paint. Return a function for cleanup (runs before next effect or unmount).
- **Dependencies**: Include every value from the component used inside the effect. Empty [] means "run once on mount." Missing deps can cause stale closures or unnecessary runs.
- **Async in effect**: The effect function cannot be async; call an async function inside it and handle promise (setState on resolve/reject). Use AbortController in cleanup to cancel in-flight fetch.
- **Typing**: State for data, loading, error (e.g. data: T | null, loading: boolean, error: Error | null). Type the fetch response and setState accordingly.
- **Pattern**: set loading true -> fetch -> set data or error, set loading false. Cleanup: abort controller.abort().

## 3. Why This Topic Matters

Most UIs load data from an API. Doing it in useEffect with proper dependencies and cleanup avoids race conditions (older request overwriting newer), leaks (state update after unmount), and missing loading/error states. Typing the response and state keeps the rest of the component safe.

## 4. TypeScript Code Examples

```tsx
interface User {
  id: number;
  name: string;
}
function UserProfile({ id }: { id: number }) {
  const [user, setUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<Error | null>(null);

  useEffect(() => {
    const ctrl = new AbortController();
    setLoading(true);
    setError(null);
    fetch(`/api/users/${id}`, { signal: ctrl.signal })
      .then((r) => r.json())
      .then((data: User) => setUser(data))
      .catch((e) => !ctrl.signal.aborted && setError(e))
      .finally(() => setLoading(false));
    return () => ctrl.abort();
  }, [id]);

  if (loading) return <p>Loading...</p>;
  if (error) return <p>Error: {error.message}</p>;
  if (!user) return null;
  return <h1>{user.name}</h1>;
}
```

## 5. Python vs TypeScript Comparison

| Aspect | Python (async) | React useEffect |
|--------|----------------|------------------|
| "When" | await in handler or task | After render; deps decide when |
| Cleanup | try/finally, task cancel | Return cleanup function |
| Race | asyncio.gather, shields | AbortController, ignore stale |
| State | Set in callback | setState in effect |

Mental model shift: The effect runs after the browser has painted. It sees the current props and state at run time. If deps change, the previous effect's cleanup runs, then the new effect runs. For fetch, cancel the previous request in cleanup so an old response does not overwrite a new one.

## 6. Common Mistakes for Python Developers

- **Making the effect callback async.** useEffect(() => { ... }) must not be async; put async logic inside and call it (e.g. (async () => { await ... })()).
- **Ignoring cleanup.** If the component unmounts or id changes, abort the fetch (or ignore the result) so you do not setState on an unmounted component or overwrite with stale data.
- **Wrong or missing deps.** Omitting a dependency can cause stale data; including too much can cause unnecessary runs. Lint rules (exhaustive-deps) help; satisfy them and add comments only when you intentionally ignore.
- **Not handling loading and error.** Always have loading and error state and render accordingly; do not leave the UI in a blank or stuck state.

## 7. Mini Exercises / Challenges

1. Fetch a single post from jsonplaceholder.typicode.com/posts/1 in useEffect with [] deps. Type the response (id, title). Show loading, then the title or an error.
2. Add a prop postId and put it in the dependency array. When postId changes, refetch. Use AbortController and abort in the cleanup.
3. Extract the fetch logic into a custom hook usePost(id: number) that returns { post, loading, error }. Use it in the component.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Fetch one post**

```tsx
interface Post {
  id: number;
  title: string;
}
function PostView() {
  const [post, setPost] = useState<Post | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<Error | null>(null);
  useEffect(() => {
    fetch("https://jsonplaceholder.typicode.com/posts/1")
      .then((r) => r.json())
      .then((data: Post) => setPost(data))
      .catch(setError)
      .finally(() => setLoading(false));
  }, []);
  if (loading) return <p>Loading...</p>;
  if (error) return <p>Error: {error.message}</p>;
  return post ? <h2>{post.title}</h2> : null;
}
```

**Exercise 2 – Refetch on postId, abort**

```tsx
useEffect(() => {
  const ctrl = new AbortController();
  setLoading(true);
  fetch(`https://jsonplaceholder.typicode.com/posts/${postId}`, { signal: ctrl.signal })
    .then((r) => r.json())
    .then((data: Post) => setPost(data))
    .catch((e) => !ctrl.signal.aborted && setError(e))
    .finally(() => setLoading(false));
  return () => ctrl.abort();
}, [postId]);
```

**Exercise 3 – usePost hook**

```tsx
function usePost(id: number) {
  const [post, setPost] = useState<Post | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<Error | null>(null);
  useEffect(() => {
    const ctrl = new AbortController();
    setLoading(true);
    fetch(`https://jsonplaceholder.typicode.com/posts/${id}`, { signal: ctrl.signal })
      .then((r) => r.json())
      .then((data: Post) => setPost(data))
      .catch((e) => !ctrl.signal.aborted && setError(e))
      .finally(() => setLoading(false));
    return () => ctrl.abort();
  }, [id]);
  return { post, loading, error };
}
```

## 9. Blog-Ready Explanation

useEffect is for side effects that depend on props or state. For fetch: set loading/error/data state, run the request, and in cleanup abort the request so you do not update unmounted components or overwrite with stale results. Type the response and state; handle loading and error in the UI. Custom hooks (e.g. usePost) encapsulate the pattern so components stay simple and reusable.
