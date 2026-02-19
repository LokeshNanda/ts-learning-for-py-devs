# Day 2 – TypeScript Setup and Toolchain

## 1. Topic Overview

TypeScript is a typed superset of JavaScript that compiles to JavaScript. The browser runs only JavaScript; your build step (the TypeScript compiler or a bundler that uses it) turns `.ts` into `.js`. This day covers how to get that pipeline in place: installing the compiler, configuring it via `tsconfig.json`, and how that compares to running Python with a virtualenv and interpreter.

## 2. Concepts to Learn

- **Compiler, not interpreter**: `tsc` reads `.ts` and emits `.js`; the runtime is the browser or Node.
- **tsconfig.json**: Target ES version, module system, strictness, outDir, include/exclude; single source of truth for the project.
- **Strict mode**: `strict: true` (or equivalent) enables design-time checks that catch many runtime bugs; treat it as default for new projects.
- **Source and output**: Keep `.ts` in source; emit to a build directory or let a bundler consume TypeScript directly.
- **Editor integration**: Types and errors surface in the IDE from the same config the compiler uses.

## 3. Why This Topic Matters

Without a consistent toolchain, you get inconsistent behavior across machines and "it works on my machine" type errors. Production codebases use a single tsconfig (or a base plus overrides), CI runs the same `tsc` or bundler, and deployment ships the compiled output. Knowing how to set this up from scratch removes dependency on boilerplate generators and lets you debug build issues.

## 4. TypeScript Code Examples

```ts
// tsconfig.json (minimal)
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "ESNext",
    "strict": true,
    "outDir": "dist",
    "rootDir": "src"
  },
  "include": ["src/**/*"]
}
```

```ts
// Compile: npx tsc
// Output: dist/*.js from src/*.ts
// HTML references <script src="dist/main.js"></script> (or use a dev server that serves the build)
```

## 5. Python vs TypeScript Comparison

| Aspect | Python | TypeScript |
|--------|--------|------------|
| Execution | Interpreter runs .py (or bytecode) | Runtime runs .js; .ts is compiled first |
| Config | venv, pyproject.toml, setup.cfg | package.json, tsconfig.json |
| "Install" | pip install, venv | npm/pnpm install; tsc is a dev dependency |
| Output | No separate build artifact for "pure" Python | Explicit build step produces .js |
| Types | Optional; checked by mypy/pyright separately | Compiler does type-checking and emit |

Mental model shift: In Python you run the same source the interpreter reads. In TypeScript you never run the .ts file; you run the emitted JavaScript. The compiler is a static checker and transpiler in one.

## 6. Common Mistakes for Python Developers

- **Expecting TypeScript to run directly.** There is no `node app.ts` that runs TypeScript without a layer (ts-node, tsx, or precompilation); in the browser you always serve compiled .js.
- **Skipping strict mode.** Leaving `strict` off invites `undefined` and `any` bugs that Python developers are not used to; enable it from the start.
- **Mixing module systems.** Use one module style (ES modules recommended) and set `module` in tsconfig; avoid mixing CommonJS and ESM in the same front-end app.
- **Committing build output.** Add `dist/` (or your outDir) to .gitignore; build in CI and on deploy, not from committed files.

## 7. Mini Exercises / Challenges

1. Create a new directory, run `npm init -y`, add TypeScript as a dev dependency, and add a minimal `tsconfig.json` with `strict: true` and an `outDir`. Write a one-line `src/index.ts` that logs to the console and compile it with `npx tsc`. Run the output with Node: `node dist/index.js`.
2. Change `target` to `ES2015` and `ES2022` and recompile; inspect the emitted JavaScript to see the difference.
3. Add a type error (e.g. assign a number to a string-typed variable) and confirm that `tsc` fails and that your editor shows the error.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Minimal project and compile**

```bash
mkdir day02 && cd day02 && npm init -y
npm install -D typescript
```

`tsconfig.json`:

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "strict": true,
    "outDir": "dist",
    "rootDir": "src"
  },
  "include": ["src/**/*"]
}
```

`src/index.ts`:

```ts
console.log("Hello from TypeScript");
```

Run: `npx tsc` then `node dist/index.js`. You should see the log. For browser, set `"module": "ESNext"` and use a script tag or dev server pointing at `dist/index.js`.

**Exercise 2 – Target and emitted code**

With `target: "ES2015"` you may see older-style output (e.g. different function form). With `target: "ES2022"` the output is closer to your source. The important point: the runtime (Node or browser) must support the target you choose.

**Exercise 3 – Type error**

In `src/index.ts` add:

```ts
const x: string = 42;
```

Run `npx tsc`. The build should fail with a type error. Your IDE should also show a red squiggle. Fix by removing the annotation or correcting the value.

## 9. Blog-Ready Explanation

Python developers are used to editing a file and running it. TypeScript adds a compile step: you write .ts, the compiler emits .js, and the environment runs the .js. That step is where type-checking happens; nothing in the browser or Node understands TypeScript natively. Getting the toolchain right means one tsconfig that defines target, module system, and strictness, and a single command (or bundler) that produces the artifact you deploy. Do not treat TypeScript as "JavaScript with comments"—treat the compiler as a required gate, and strict mode as the default. Once that is in place, the rest of the curriculum builds on it.
