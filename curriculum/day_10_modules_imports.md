# Day 10 – Modules and Imports

## 1. Topic Overview

TypeScript uses JavaScript's module system: ES modules (import/export) or CommonJS (require/module.exports). The compiler can emit either based on tsconfig. This day covers writing and consuming modules, default vs named exports, type-only imports, and how path resolution and barrel files work so you can structure a multi-file project.

## 2. Concepts to Learn

- **Export**: named (`export function f() {}`, `export { x }`), default (`export default class C {}`). One default per module.
- **Import**: named (`import { f } from "./mod"`), default (`import C from "./mod"`), namespace (`import * as M from "./mod"`).
- **type-only imports**: `import type { T } from "./mod"` or `import { type T } from "./mod"` so the import is erased and avoids circular runtime dependencies.
- **Barrel files**: index.ts that re-exports from sibling files; consumers import from the directory.
- **Paths and resolution**: Relative (./, ../) and tsconfig paths (e.g. "@/" for src). Compiler resolves for types; bundler or Node resolves at runtime.

## 3. Why This Topic Matters

Production code is split across files and packages. Clear export/import boundaries keep dependencies explicit and allow tree-shaking. Type-only imports prevent type-only modules from pulling in runtime code and help with cycles. Understanding modules is required before adding a bundler or working in a monorepo.

## 4. TypeScript Code Examples

```ts
// math.ts
export function add(a: number, b: number): number {
  return a + b;
}
export const PI = 3.14;

// app.ts
import { add, PI } from "./math";
import type { Config } from "./types";
```

```ts
// types.ts – only types
export interface Config {
  timeout: number;
}
// index.ts (barrel)
export { add, PI } from "./math";
export type { Config } from "./types";
```

## 5. Python vs TypeScript Comparison

| Aspect | Python | TypeScript |
|--------|--------|------------|
| Unit of reuse | Module (file) or package | Module (file); packages via npm |
| Import | import x, from x import y | import x, import { y } from "x" |
| Default export | No; convention is __all__ or main name | export default ...; one per module |
| Types in imports | Not separate; annotations in code | import type for type-only imports (erased) |
| Resolution | sys.path, package dirs | tsconfig paths; Node/bundler resolution |

Mental model shift: One file is one module. Exports are the public API; everything else is private. Use import type when you only need types so the emitted code does not depend on that module at runtime (and to avoid circular dependency issues).

## 6. Common Mistakes for Python Developers

- **Mixing default and named exports inconsistently.** Prefer named exports for predictability and refactoring; use default for a single "main" export (e.g. a component or app).
- **Importing types as values.** If a module only exports types, use import type so it is erased; otherwise you may pull in a file that only had types and get runtime errors.
- **Circular dependencies.** A imports B, B imports A; can cause undefined at runtime. Break cycles with dependency inversion or type-only imports where one side only needs types.

## 7. Mini Exercises / Challenges

1. Create a module utils.ts that exports a function and a constant. Import both in main.ts and use them.
2. Create a types.ts that exports only an interface. Import it in main.ts with import type and confirm the emitted JS has no require for types.ts.
3. Add an index.ts that re-exports from utils and types. Import from "." (the directory) in main and verify it works.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – utils module**

```ts
// utils.ts
export function double(n: number): number {
  return n * 2;
}
export const DEFAULT_COUNT = 10;

// main.ts
import { double, DEFAULT_COUNT } from "./utils";
console.log(double(DEFAULT_COUNT));
```

**Exercise 2 – type-only import**

```ts
// types.ts
export interface Options {
  limit: number;
}
// main.ts
import type { Options } from "./types";
const o: Options = { limit: 5 };
// Emitted main.js: no require("./types") if nothing else imports it; with import type, types.ts is not referenced in JS.
```

**Exercise 3 – barrel**

```ts
// index.ts
export { double, DEFAULT_COUNT } from "./utils";
export type { Options } from "./types";
// main.ts
import { double, type Options } from ".";
```

## 9. Blog-Ready Explanation

Modules define boundaries: what is public (exported) and what is private. Use named exports for most code; use default when you have a single logical export (e.g. a React component file). Use import type for types so the runtime dependency graph stays minimal and circular type-only dependencies do not cause runtime issues. Barrel files (index.ts) give a single entry point for a folder. The compiler and bundler use tsconfig and Node resolution to find modules; keep imports consistent with your project structure.
