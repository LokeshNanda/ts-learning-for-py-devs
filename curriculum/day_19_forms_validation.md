# Day 19 – Forms and Validation

## 1. Topic Overview

Forms collect user input. In the browser you work with form elements (form, input, select, textarea), submit events, and validation (HTML5 attributes, then custom logic in TypeScript). This day covers reading and setting values in a typed way, preventing default submit, client-side validation patterns, and how that fits with server-side validation (which remains authoritative).

## 2. Concepts to Learn

- **Form element**: document.querySelector("form"); form.elements or named inputs; submit event (preventDefault() to handle in JS).
- **Reading values**: input.value (string), input.checked (boolean), select.value; type inputs (number, email) and validate before trusting.
- **Validation**: required, min/max, pattern in HTML; in TypeScript, check before submit and show errors next to fields or in a summary.
- **Typed form data**: Define an interface for the form result; build it from the DOM or use FormData and then parse/validate into that type.
- **Accessibility**: Associate labels, use aria-invalid and aria-describedby for errors so screen readers announce validation state.

## 3. Why This Topic Matters

Most UIs include forms. Reading values correctly (and typing them), validating on the client for UX, and submitting via fetch (Day 20) are standard. Client-side validation is for feedback; server validation is for security and correctness. Production forms are accessible and keep validation logic in one place.

## 4. TypeScript Code Examples

```ts
interface FormData {
  email: string;
  age: number;
}
function getFormData(form: HTMLFormElement): FormData {
  const email = (form.elements.namedItem("email") as HTMLInputElement).value;
  const age = Number((form.elements.namedItem("age") as HTMLInputElement).value);
  return { email, age };
}

function validate(data: FormData): string[] {
  const errors: string[] = [];
  if (!data.email.includes("@")) errors.push("Invalid email");
  if (Number.isNaN(data.age) || data.age < 0) errors.push("Invalid age");
  return errors;
}

form.addEventListener("submit", (e) => {
  e.preventDefault();
  const data = getFormData(form);
  const errors = validate(data);
  if (errors.length) {
    showErrors(errors);
    return;
  }
  submitForm(data);
});
```

## 5. Python vs TypeScript Comparison

| Aspect | Python (backend) | TypeScript (browser) |
|--------|------------------|----------------------|
| Form input | request.form, request.args, Pydantic | form.elements, FormData; parse and validate |
| Validation | Pydantic, validators | HTML5 + custom; return list of errors |
| Submit | POST handler | preventDefault(); fetch() to API |
| Errors | Return 400 + error dict | Show inline or summary in DOM |

Mental model shift: The server always re-validates. Client validation is for immediate feedback and fewer round-trips. Type the form data and validation result so invalid data never flows into the rest of the app.

## 6. Common Mistakes for Python Developers

- **Trusting client-side validation only.** Never rely on it for security; the server must validate again. Use client validation for UX.
- **Reading values without parsing.** input.value is always string; parse number/date and validate. Do not assume type="number" gives you a number in JS.
- **Forgetting preventDefault on submit.** If you handle submit in JS (e.g. fetch), call e.preventDefault() or the form will do a full-page POST.
- **Not associating errors with fields.** Use aria-invalid and aria-describedby (or visible error text with id) so screen readers and users see which field failed.

## 7. Mini Exercises / Challenges

1. Create a form with email and password. On submit (preventDefault), read the values, validate (non-empty, email contains "@"), and log the object or errors.
2. Add a numeric field (e.g. age). Parse it to number and validate range (0–150). Include it in the typed form data object.
3. Show validation errors in the DOM: either next to each field or in a single list. Clear errors when the user submits again or changes the field.

## 8. Solutions to the Mini Exercises / Challenges

**Exercise 1 – Email and password**

```ts
const form = document.querySelector("form");
form?.addEventListener("submit", (e) => {
  e.preventDefault();
  const email = (form.elements.namedItem("email") as HTMLInputElement).value;
  const password = (form.elements.namedItem("password") as HTMLInputElement).value;
  const errors: string[] = [];
  if (!email.includes("@")) errors.push("Invalid email");
  if (!password) errors.push("Password required");
  if (errors.length) {
    console.log(errors);
    return;
  }
  console.log({ email, password });
});
```

**Exercise 2 – Age with range**

```ts
const ageInput = form.elements.namedItem("age") as HTMLInputElement;
const age = Number(ageInput.value);
if (Number.isNaN(age) || age < 0 || age > 150) {
  errors.push("Age must be 0–150");
}
```

**Exercise 3 – Show errors in DOM**

```ts
const errEl = document.getElementById("errors");
function showErrors(errors: string[]) {
  if (!errEl) return;
  errEl.innerHTML = "";
  errors.forEach((msg) => {
    const p = document.createElement("p");
    p.textContent = msg;
    p.setAttribute("role", "alert");
    errEl.appendChild(p);
  });
}
// Clear on submit before re-validating, or on input change.
```

## 9. Blog-Ready Explanation

Forms are the main way users send data. Read values from the form, parse and validate into a typed object, and only then submit (e.g. via fetch). Use preventDefault() when handling submit in JavaScript. Client-side validation improves UX; server-side validation is mandatory. Show errors in the DOM and tie them to fields with aria-invalid and aria-describedby for accessibility. Keep validation logic in one place and derive the UI from the result.
