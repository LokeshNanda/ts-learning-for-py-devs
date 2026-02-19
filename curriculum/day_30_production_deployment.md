# Day 30 – Production Patterns and Deployment

## 1. Topic Overview

Production means building for performance and reliability: optimized bundles, environment-specific config, error boundaries, and deployment as static assets or through a host. This day summarizes patterns: build and env, code splitting, error handling in the UI, and shipping the output (e.g. static host, CDN) so the app runs correctly in production.

## 2. Concepts to Learn

- **Build**: npm run build produces dist/ (or similar). Minified, tree-shaken, hashed filenames. Set NODE_ENV=production (or equivalent) so the app and libraries strip dev code.
- **Environment variables**: In Vite, import.meta.env; only VITE_* are exposed to the client. Use for API base URL, feature flags. Never put secrets in client-side env.
- **Code splitting**: Dynamic import() so routes or heavy components load on demand. Reduces initial bundle size; Vite/Rollup split chunks automatically when you use import().
- **Error boundaries (React)**: Catch errors in the component tree and show a fallback UI so one failing component does not blank the page. Log or send errors to a service.
- **Deployment**: dist/ is static files. Serve with any static host (Vercel, Netlify, S3+CloudFront, nginx). Configure SPA fallback (index.html for client routes) and correct cache headers for hashed assets.

## 3. Why This Topic Matters

Development and production differ: different URLs, smaller bundles, no source maps (or only for reporting), and real users and errors. Knowing how to build, what to expose via env, and how to deploy static output closes the loop from writing TypeScript to running it in production.

## 4. TypeScript Code Examples

```ts
// API base from env (Vite)
const API_BASE = import.meta.env.VITE_API_BASE ?? "/api";

// Lazy-loaded component (React) for code splitting
const Heavy = lazy(() => import("./Heavy"));
// In JSX: <Suspense fallback={<Spinner />}><Heavy /></Suspense>
```

```tsx
// Minimal error boundary (React)
class ErrorBoundary extends React.Component<
  { children: React.ReactNode; fallback: React.ReactNode },
  { hasError: boolean }
> {
  state = { hasError: false };
  static getDerivedStateFromError() {
    return { hasError: true };
  }
  componentDidCatch(error: Error, info: React.ErrorInfo) {
    console.error(error, info);
  }
  render() {
    return this.state.hasError ? this.props.fallback : this.props.children;
  }
}
```

## 5. Python vs TypeScript Comparison

| Aspect | Python (backend) | TypeScript (front-end build) |
|--------|------------------|-----------------------------|
| "Production" | Gunicorn, env, no debug | Build step, NODE_ENV, minify |
| Config | os.environ, .env | import.meta.env, build-time only |
| Deployment | Process, container, server | Static files; CDN or static host |
| Errors | Logging, Sentry | Error boundary, log or report to service |

Mental model shift: The front end is static assets. The build step is the gate; env is baked in at build time. Deployment is "serve the built files and point SPA routes to index.html." No server process for the UI itself unless you add SSR.

## 6. Common Mistakes for Python Developers

- **Putting secrets in client env.** Anything in import.meta.env is in the bundle and visible to users. Use env only for non-secret config (API URL, feature flags). Secrets stay on the server.
- **No SPA fallback.** Client-side routes need the server to return index.html for all paths (or at least for app routes); otherwise refreshing or direct links return 404.
- **Skipping error boundaries.** One thrown error in React can unmount the whole tree; wrap route-level or app-level content in an error boundary and show a fallback + log.
- **Deploying without testing the build.** Run npm run build and npm run preview (or serve dist/) locally before deploying so you catch build-only or env issues.

## 7. Mini Exercises / Challenges

1. Add a VITE_API_BASE env variable and use it in a fetch call. Set it in .env and .env.production with different values. Run dev and build; confirm production build uses the production value (e.g. log it or check Network).
2. Split a heavy route or component with React.lazy and Suspense. Build and inspect the chunk files (e.g. separate .js for the lazy module).
3. Wrap the root or main route of a React app in an error boundary that shows "Something went wrong" and logs the error. Trigger an error (e.g. throw in a component) and confirm the fallback appears.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Env in build**

.env: VITE_API_BASE=http://localhost:3000/api  
.env.production: VITE_API_BASE=https://api.example.com  
In code: const base = import.meta.env.VITE_API_BASE; fetch(`${base}/users`).  
Run build; open built JS and search for the production URL to confirm substitution.

**Exercise 2 – Lazy and chunk**

```tsx
const Page = React.lazy(() => import("./Page"));
// In app: <Suspense fallback={<div>Loading...</div>}><Page /></Suspense>
```

After build, dist/ should contain a separate chunk (e.g. Page-xxx.js) loaded when Page is first rendered.

**Exercise 3 – Error boundary**

Wrap the app (or main router content) in <ErrorBoundary fallback={<div>Something went wrong</div>}>...</ErrorBoundary>. In a child, add a button that throws when clicked. Click it; the fallback should render and the error should log.

## 9. Blog-Ready Explanation

Production is build plus deployment. Build with env set for production; use env only for non-secret config. Split code with dynamic import and Suspense to keep initial load small. Use error boundaries so runtime errors do not blank the app. Deploy the built static files and configure the server so SPA routes return index.html. That is the minimal production loop; from here you add monitoring, analytics, and more advanced deployment as needed.
