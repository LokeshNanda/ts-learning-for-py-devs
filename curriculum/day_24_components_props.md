# Day 24 – Components and Props

## 1. Topic Overview

Components receive data via props and can render child components by passing them props. Composition (parent passes props to children, children can accept children via props.children or a slot) is how you build the tree. This day deepens prop typing: optional props, default values, union types for variants, and typing children so your component API is clear and type-safe.

## 2. Concepts to Learn

- **Props interface**: All props in one interface; optional with ?; default in destructuring (e.g. variant = "primary").
- **children**: type as React.ReactNode (anything renderable). Use {children} in JSX where the content should go.
- **Variant props**: type status: "idle" | "loading" | "error" so callers get autocomplete and you can narrow inside the component.
- **Rest and spread**: ...rest for DOM props (e.g. div); extend HTMLAttributes or use a specific element type for pass-through.
- **Composition**: Parent renders Child with props; Child can render its own children. Type each layer's props explicitly.

## 3. Why This Topic Matters

Real UIs are built from many components; props are the contract between parent and child. Good prop types document the API and prevent invalid combinations. Children and composition let you build layouts (e.g. Card with a header and body) without duplicating structure.

## 4. TypeScript Code Examples

```tsx
interface CardProps {
  title: string;
  children?: React.ReactNode;
}
export function Card({ title, children }: CardProps) {
  return (
    <div className="card">
      <h3>{title}</h3>
      {children}
    </div>
  );
}

interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: "primary" | "secondary";
}
export function Button({ variant = "primary", children, ...rest }: ButtonProps) {
  return (
    <button className={`btn btn--${variant}`} {...rest}>
      {children}
    </button>
  );
}
```

## 5. Python vs TypeScript Comparison

| Aspect | Python | React + TypeScript |
|--------|--------|--------------------|
| "Props" | Function/keyword args, TypedDict | Single props object; interface |
| Children | Nested template or component args | children: React.ReactNode |
| Defaults | def f(a=1) | props with ? and default in destructuring |
| Pass-through | **kwargs | ...rest and spread |

Mental model shift: Every component has one props object. Optional and variant props are typed so the caller cannot pass invalid values. Children are just a special prop that holds the content between tags.

## 6. Common Mistakes for Python Developers

- **Not typing children when used.** If you render {props.children}, type children?: React.ReactNode so callers know they can pass content.
- **Overusing any for "flexible" props.** Use union types or discriminated props (e.g. variant) so invalid combinations are caught.
- **Spreading untrusted props onto DOM.** Only spread props you intend to pass (e.g. rest from ButtonProps that extend button attributes); avoid spreading arbitrary objects onto elements.

## 7. Mini Exercises / Challenges

1. Build a Layout component with optional header and footer (ReactNode) and required children. Render header, children, footer in order.
2. Build a Badge component with label: string and variant: "info" | "warn" | "error". Apply a class based on variant (e.g. badge--info).
3. Build a List component that accepts items: T[] and renderItem: (item: T) => ReactNode. Render a ul with one li per item using renderItem. Type it with a generic so the item type is preserved.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Layout**

```tsx
interface LayoutProps {
  header?: React.ReactNode;
  footer?: React.ReactNode;
  children: React.ReactNode;
}
export function Layout({ header, footer, children }: LayoutProps) {
  return (
    <div>
      {header && <header>{header}</header>}
      <main>{children}</main>
      {footer && <footer>{footer}</footer>}
    </div>
  );
}
```

**Exercise 2 – Badge**

```tsx
interface BadgeProps {
  label: string;
  variant: "info" | "warn" | "error";
}
export function Badge({ label, variant }: BadgeProps) {
  return <span className={`badge badge--${variant}`}>{label}</span>;
}
```

**Exercise 3 – Generic List**

```tsx
interface ListProps<T> {
  items: T[];
  renderItem: (item: T) => React.ReactNode;
}
export function List<T>({ items, renderItem }: ListProps<T>) {
  return (
    <ul>
      {items.map((item, i) => (
        <li key={i}>{renderItem(item)}</li>
      ))}
    </ul>
  );
}
```

## 9. Blog-Ready Explanation

Components communicate via props. Type every prop: required vs optional, variants as unions, and children as ReactNode when the component wraps content. Use generics when the component is generic over item type (e.g. List<T>). Composition—parent passes props and children—is how you build the UI tree without duplication. Clear prop types are the contract that keeps the tree maintainable.
