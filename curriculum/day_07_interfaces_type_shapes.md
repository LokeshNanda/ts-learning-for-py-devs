# Day 7 – Interfaces and Type Shapes

## 1. Topic Overview

Interfaces in TypeScript describe the shape of objects: which properties exist and their types. They are the main way to type API payloads, component props, and configuration. Unlike classes, interfaces are purely compile-time; they do not emit any JavaScript. This day covers defining and extending interfaces and how they compare to Python's dataclasses or TypedDict.

## 2. Concepts to Learn

- **Interface definition**: `interface User { id: number; name: string; }`; optional properties with `?`; readonly for immutability.
- **Structural typing**: Types are compatible when the shape matches; no need to "implement" an interface explicitly for plain objects.
- **Extending interfaces**: `interface Admin extends User { role: string; }`; multiple extends allowed.
- **Index signatures**: `[key: string]: number` for dictionary-like objects; use when property names are dynamic.
- **interface vs type**: For object shapes they are similar; interface can be extended and merged (declaration merging); type can express unions and mapped types.

## 3. Why This Topic Matters

Real code passes objects between functions and across module boundaries. Interfaces document and enforce those contracts: "this function expects an object with at least these properties and types." API responses, form state, and component props are typically typed with interfaces so refactors and call sites stay in sync.

## 4. TypeScript Code Examples

```ts
interface User {
  id: number;
  name: string;
  email?: string;
}

function displayName(user: User): string {
  return user.name;
}
displayName({ id: 1, name: "Alice" });  // ok; email optional

interface Config {
  timeout: number;
  [key: string]: string | number;  // index signature
}
```

```ts
interface ApiResponse<T> {
  data: T;
  status: number;
}
const res: ApiResponse<User> = await fetchUser();
```

## 5. Python vs TypeScript Comparison

| Aspect | Python | TypeScript |
|--------|--------|------------|
| Object shape | TypedDict, dataclass, or Protocol | interface or type with object shape |
| Optional fields | Optional[T], default in dataclass | property?: T |
| Structural vs nominal | Duck typing at runtime; typing uses structure | Structural: shape matters, not name of type |
| Runtime presence | Classes/dataclasses exist at runtime | Interfaces are erased; only shape is checked at compile time |

Mental model shift: In Python you often use classes or dataclasses for "typed objects"; in TypeScript plain objects satisfy interfaces as long as the shape matches. You do not need a class to implement an interface; any object with the right properties will do.

## 6. Common Mistakes for Python Developers

- **Expecting interfaces at runtime.** There is no "instanceof Interface"; use type guards or runtime checks if you need to discriminate at runtime.
- **Overusing index signatures.** They make every string key valid; prefer explicit optional properties when the set of keys is known.
- **Mixing interface and class for data only.** For data transfer objects (DTOs, API responses), interface + plain object is enough; use classes when you need methods and identity.

## 7. Mini Exercises / Challenges

1. Define an interface for a "Task" (id, title, done boolean, optional dueDate). Write a function that takes Task[] and returns only tasks where done is true.
2. Extend Task with an interface "PriorityTask" that adds priority: number. Create a plain object that satisfies PriorityTask and pass it to a function that accepts Task.
3. Define an interface with an index signature for a string-to-number map. Assign an object with a few known keys and one extra key; confirm TypeScript accepts it.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Task interface**

```ts
interface Task {
  id: number;
  title: string;
  done: boolean;
  dueDate?: Date;
}
function completed(tasks: Task[]): Task[] {
  return tasks.filter((t) => t.done);
}
```

**Exercise 2 – PriorityTask extends Task**

```ts
interface PriorityTask extends Task {
  priority: number;
}
function takeTask(t: Task) {
  console.log(t.title);
}
const pt: PriorityTask = { id: 1, title: "Fix bug", done: false, priority: 1 };
takeTask(pt);  // ok; PriorityTask is a Task
```

**Exercise 3 – Index signature**

```ts
interface StringToNumber {
  [key: string]: number;
}
const map: StringToNumber = { a: 1, b: 2, other: 99 };
```

## 9. Blog-Ready Explanation

Interfaces describe object shapes. TypeScript uses structural typing: if an value has the right properties and types, it is assignable whether or not it was declared as that interface. Use interfaces for API boundaries, props, and config; use optional and readonly where appropriate. They exist only at compile time and are the primary tool for typing the objects that flow through your application.
