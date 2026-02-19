# Day 22 – Build Tools (Vite) and Project Structure

## 1. Topic Overview

Vite is a build tool and dev server: it uses esbuild for fast TypeScript transpilation and Rollup (or similar) for production builds. You get a single command to run the app with hot reload and a single command to output optimized bundles. This day covers creating a Vite project, project layout (src, public, index.html), and how it replaces manual tsc + file serving for front-end apps.

## 2. Concepts to Learn

- **Vite commands**: npm create vite@latest; dev with npm run dev (dev server + HMR); build with npm run build (output in dist/); preview to serve dist.
- **Entry**: index.html at project root; it references <script type="module" src="/src/main.ts">. Vite resolves and compiles TypeScript and CSS.
- **Project structure**: src/ for TS and CSS; public/ for static assets; index.html at root. Imports use path aliases (e.g. @/ for src) if configured.
- **TypeScript**: Vite uses esbuild for transpilation only (no type-check by default); run tsc --noEmit in CI or as a separate script for type-checking.
- **Environment**: .env files and import.meta.env; Vite injects env at build time.

## 3. Why This Topic Matters

Manual tsc and script tags do not scale: you need bundling, hashing, and a fast dev loop. Vite is the modern default for new front-end projects. Understanding where files go and how the dev server and build relate to TypeScript and the browser prepares you for real projects and for adding React (Day 23) or other frameworks on top.

## 4. TypeScript Code Examples

```ts
// src/main.ts – entry
import "./style.css";
document.addEventListener("DOMContentLoaded", () => {
  const app = document.getElementById("app");
  if (app) app.textContent = "Hello Vite";
});
```

```html
<!-- index.html at project root -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>App</title>
  </head>
  <body>
    <div id="app"></div>
    <script type="module" src="/src/main.ts"></script>
  </body>
</html>
```

## 5. Python vs TypeScript Comparison

| Aspect | Python | TypeScript (Vite) |
|--------|--------|-------------------|
| "Run" dev | uvicorn, flask run, etc. | npm run dev (Vite dev server) |
| Build | Often no artifact; or Docker/image | npm run build -> dist/ (static files) |
| Env | os.environ, .env with python-dotenv | import.meta.env, .env files |
| Config | pyproject.toml, .env | vite.config.ts, tsconfig.json, .env |

Mental model shift: The dev server compiles and serves on the fly; the build step produces static files you deploy. Type-checking can be separate (tsc --noEmit) so you keep strict checking without slowing the dev server.

## 6. Common Mistakes for Python Developers

- **Expecting tsc to run in the Vite pipeline.** Vite uses esbuild for TS (transpile only); add "tsc --noEmit" to your lint/CI step for type-checking.
- **Putting index.html inside src.** Vite expects index.html at the project root; the script src points into src/.
- **Using Node-style require or __dirname.** In Vite you use ES modules and import.meta.url; avoid Node globals unless you use Vite Node plugins.

## 7. Mini Exercises / Challenges

1. Create a new Vite project (vanilla TS template). Run the dev server and open the app; change src/main.ts and confirm HMR updates the page.
2. Add a second module src/utils.ts that exports a function; import it in main.ts and use it. Confirm the dev server still works and the build includes it.
3. Run the build and serve the dist output (npm run preview). Confirm the app works the same as in dev.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Create and run**

```bash
npm create vite@latest my-app -- --template vanilla-ts
cd my-app && npm install && npm run dev
```

Edit src/main.ts (e.g. change the text); the page should update without full reload.

**Exercise 2 – Second module**

```ts
// src/utils.ts
export function greet(name: string): string {
  return `Hello, ${name}`;
}
// src/main.ts
import { greet } from "./utils";
app.textContent = greet("Vite");
```

**Exercise 3 – Build and preview**

```bash
npm run build
npm run preview
```

Open the URL shown; the app should behave like dev. dist/ contains the bundled JS and assets.

## 9. Blog-Ready Explanation

Vite gives you a fast dev server and a production build. The entry is index.html pointing at a TypeScript module in src/. Vite compiles TS and bundles dependencies; in production you deploy the contents of dist/. Run tsc --noEmit separately for full type-checking. This is the standard setup before adding a UI framework; the same project can be extended with React or Vue by changing the template or adding the corresponding Vite plugin.
