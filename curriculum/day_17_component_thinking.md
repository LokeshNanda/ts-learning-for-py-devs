# Day 17 – Component Thinking (without a framework)

## 1. Topic Overview

A component is a unit of UI: a function (or pattern) that takes inputs (props/state) and returns or updates a piece of the DOM. You can build components without React or Vue by hand: functions that create elements, attach event handlers, and optionally update in place when data changes. This day introduces that mental model and a minimal implementation so you see what frameworks later abstract.

## 2. Concepts to Learn

- **Component as function**: (props) => HTMLElement; the function creates and returns a DOM subtree.
- **Props**: Plain object passed in; typed with an interface. Drives structure and initial content.
- **Encapsulation**: Component owns its DOM creation and event wiring; parent only passes props and gets a node back.
- **No virtual DOM**: Direct DOM creation and, when "state" changes, either replace the node or update specific properties (manual "re-render").
- **Composition**: Parent component creates children by calling their functions and appending the returned elements.

## 3. Why This Topic Matters

Frameworks are built on the idea of components. Doing it once by hand clarifies what "component" means: inputs, output (DOM), and ownership of behavior. When you move to React you will recognize props, state, and composition; the difference is declarative updates and a virtual DOM instead of manual DOM mutation.

## 4. TypeScript Code Examples

```ts
interface ButtonProps {
  label: string;
  onClick: () => void;
}
function Button(props: ButtonProps): HTMLButtonElement {
  const btn = document.createElement("button");
  btn.textContent = props.label;
  btn.addEventListener("click", props.onClick);
  return btn;
}

interface CardProps {
  title: string;
  body: string;
}
function Card(props: CardProps): HTMLElement {
  const card = document.createElement("div");
  card.className = "card";
  const title = document.createElement("h3");
  title.textContent = props.title;
  const body = document.createElement("p");
  body.textContent = props.body;
  card.append(title, body);
  return card;
}
```

```ts
// Composition
const card = Card({ title: "Hello", body: "World" });
const btn = Button({ label: "OK", onClick: () => console.log("ok") });
document.body.append(card, btn);
```

## 5. Python vs TypeScript Comparison

| Aspect | Python (e.g. server templates) | TypeScript (browser components) |
|--------|--------------------------------|----------------------------------|
| "Component" | Template partial, macro, or function returning HTML string | Function returning DOM nodes (or updating them) |
| Props | Template context, dict | Typed object argument |
| State | Server session or request | In closure or object; manual update and re-render |
| Composition | Include/extends or nested calls | Call child component functions, append nodes |

Mental model shift: Components are the unit of reuse and encapsulation. They receive props and produce DOM. Without a framework you do updates by replacing nodes or mutating them; frameworks automate "when state changes, update the DOM."

## 6. Common Mistakes for Python Developers

- **Putting too much in one component.** Split by responsibility (e.g. one component per card, button, form section) so you can reuse and test.
- **Leaking DOM or events.** The component that creates a node should own its listeners; when "removing" the component, remove listeners if you keep references to avoid leaks.
- **Mixing data and DOM.** Keep props and state as data; derive the DOM from them in one place (the component function). Do not scatter DOM updates from random callbacks without a clear flow.

## 7. Mini Exercises / Challenges

1. Implement a TextField component: (props: { label: string; value: string; onChange: (v: string) => void }) => HTMLElement. It should render a label, an input, and wire onChange to the input's input event.
2. Implement a List component: (props: { items: string[] }) => HTMLElement. It renders a ul with an li per item. Use it with an array of three strings.
3. Compose: a Panel that takes a title string and an array of strings, and renders a heading plus your List component. Append the Panel to the body.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – TextField**

```ts
interface TextFieldProps {
  label: string;
  value: string;
  onChange: (v: string) => void;
}
function TextField(props: TextFieldProps): HTMLElement {
  const wrap = document.createElement("div");
  const label = document.createElement("label");
  label.textContent = props.label;
  const input = document.createElement("input");
  input.type = "text";
  input.value = props.value;
  input.addEventListener("input", () => props.onChange(input.value));
  wrap.append(label, input);
  return wrap;
}
```

**Exercise 2 – List**

```ts
function List(props: { items: string[] }): HTMLElement {
  const ul = document.createElement("ul");
  props.items.forEach((text) => {
    const li = document.createElement("li");
    li.textContent = text;
    ul.appendChild(li);
  });
  return ul;
}
```

**Exercise 3 – Panel**

```ts
function Panel(props: { title: string; items: string[] }): HTMLElement {
  const panel = document.createElement("div");
  panel.className = "panel";
  const h2 = document.createElement("h2");
  h2.textContent = props.title;
  panel.appendChild(h2);
  panel.appendChild(List({ items: props.items }));
  return panel;
}
document.body.appendChild(Panel({ title: "Items", items: ["A", "B", "C"] }));
```

## 9. Blog-Ready Explanation

A component is a function from props to DOM. It encapsulates structure and behavior; the parent only passes data and gets a node. Without a framework you create elements explicitly and wire events; when data changes you either recreate the node or update it manually. This is what frameworks abstract with declarative UI and efficient updates. Building it once by hand makes the component model concrete and prepares you for React or Vue.
