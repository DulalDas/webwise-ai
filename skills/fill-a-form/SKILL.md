---
name: fill-a-form
description: Fill in a web form safely - read every field, its label and whether it is required before typing, stop before passwords, payments and consent, then verify the submit landed. Use whenever a task means typing into a page rather than only reading it.
---

# Fill a form

Typing is where a careful reading task turns into a mistake someone has to clean up. Read the form first, fill only what the user asked for, and check what happened after you submit.

## 1. Read the form as data

With the `readable-web` tool:

```bash
python readable_web.py "https://site.example/checkout" --forms
```

Each form comes back with its action, method, submit button, every field's name, type, label and `required` flag, dropdown options, and the hints `has_password`, `has_file_upload` and `payment_hint`. Without the tool, list the labels yourself from the page text or the accessibility tree. A screenshot is the last resort, not the first.

## 2. Decide before typing

- **Password field or `has_password`?** A human signs in. Stop and hand off.
- **`payment_hint` or a pay button?** A human approves the exact total. Stop and hand off.
- **Consent, terms, age or identity declaration?** The human agrees, not you.
- **Any field you would have to invent a value for?** Do not invent it. Ask.

## 3. Fill

- Match the value to the label, not to the nearest box on screen.
- Never type a secret the user did not give you for this site and this step.
- Leave pre-ticked marketing or "remember me" boxes as they are unless the user asked.
- Dropdowns: open, read, click the option text. Date pickers: type or step through, then verify the displayed date.
- Upload only a file the user named for this task.

## 4. Submit once, then verify

A slow submit is not a failed submit. Re-read the page before retrying, and say in your report if you retried. After submitting, look for a confirmation page, an order or reference number, field-level error text, or a state change you can check independently (the item in the basket, the message in the thread).

If you cannot find evidence that it worked, say that. "I clicked submit" is not evidence.

## 5. Report

The site and page, what you filled, what you submitted, the evidence you saw, and anything left for the human. If the form asked for something you did not have, name the field and stop.

---
Created by [Dulal Das](https://www.facebook.com/share/1CJkZsQtna/).
