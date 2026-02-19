# Day 11 – Classes and Prototypes

## 1. Topic Overview

JavaScript has classes (ES2015+) that sit on top of the prototype system. TypeScript types classes with the same syntax and adds visibility (public, private, protected), readonly, and parameter properties. Understanding that classes are constructor functions plus a prototype helps when you debug or interact with libraries that use prototypes directly.

## 2. Concepts to Learn

- **Class syntax**: class C { constructor(); method(); } Instance type is C; constructor type is typeof C.
- **Prototypes**: Methods live on C.prototype; instances delegate to it. "extends" sets up the prototype chain.
- **Visibility**: public (default), private (# or private), protected. TypeScript enforces at compile time; # is real private in emitted ES.
- **Parameter properties**: constructor(public name: string) declares and assigns in one step.
- **Static members**: static method(); belong to the constructor, not instances. Typed as C.method.

## 3. Why This Topic Matters

Classes are used for stateful components, services, and domain models. TypeScript's typing catches wrong method calls and missing properties. Knowing that "this" in methods depends on how they are called (Day 4) and that subclassing is prototype-based avoids surprises when extending or passing methods around.

## 4. TypeScript Code Examples

```ts
class Task {
  constructor(
    public id: number,
    public title: string,
    private done = false
  ) {}
  complete(): void {
    this.done = true;
  }
  isDone(): boolean {
    return this.done;
  }
}
const t = new Task(1, "Learn TS");
t.complete();
```

```ts
class TimedTask extends Task {
  constructor(id: number, title: string, public due: Date) {
    super(id, title);
  }
}
```

## 5. Python vs TypeScript Comparison

| Aspect | Python | TypeScript |
|--------|--------|------------|
| Inheritance | class B(A): super() | class B extends A { super() } |
| Privacy | _name convention; __ for mangling | private / # (TS/ES) |
| Instance vs class | self, cls; @staticmethod, @classmethod | this; static method |
| Multiple inheritance | Supported (MRO) | Not supported; use composition or mixins |

Mental model shift: Single inheritance and prototype chain. super() must be called before using this in a subclass constructor. Private in TypeScript is compile-time only unless you use #, which emits real private fields.

## 6. Common Mistakes for Python Developers

- **Forgetting to call super() in a subclass constructor.** Required before accessing this. TypeScript will error if you use this before super.
- **Using class for data-only DTOs.** For plain data, interface + object literal is simpler; use classes when you need methods and encapsulation.
- **Assuming private is enforced at runtime.** private (pre-#) is only compile-time; use # for runtime privacy if needed.

## 7. Mini Exercises / Challenges

1. Define a class with a constructor using parameter properties (e.g. name, id). Add a method that returns a string using those fields.
2. Extend that class with a subclass that adds one new property and calls super() in its constructor.
3. Add a static method that creates an instance (factory) and type it so the return type is the instance type.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Parameter properties**

```ts
class Item {
  constructor(public id: number, public name: string) {}
  describe(): string {
    return `#${this.id}: ${this.name}`;
  }
}
```

**Exercise 2 – Subclass**

```ts
class LabeledItem extends Item {
  constructor(id: number, name: string, public label: string) {
    super(id, name);
  }
}
```

**Exercise 3 – Static factory**

```ts
class Item {
  constructor(public id: number, public name: string) {}
  static create(name: string): Item {
    return new Item(Math.floor(Math.random() * 1e6), name);
  }
}
const i = Item.create("Thing");
```

## 9. Blog-Ready Explanation

Classes in TypeScript are typed constructor functions with a prototype. Use them when you need identity, methods, and encapsulation; use interfaces and plain objects for data. Parameter properties and visibility (private/#) keep boilerplate low and intent clear. Subclass with extends and always call super() before using this. The prototype chain is how inheritance works at runtime; TypeScript's types model it so you get checking and autocomplete.
