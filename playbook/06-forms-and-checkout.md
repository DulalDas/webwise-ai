# Forms, checkout and after-submit checks

A form is the point where reading turns into acting. Most of the damage an agent does on the web happens here: the wrong field, a double submit, a password typed into the wrong page. Read the form before you touch it.

## 1. Read the form first

Get the form's structure as data, not from a screenshot:

```bash
python readable-web/readable_web.py "https://shop.example/checkout" --forms
```

You get, per form: the action, the method, every field with its label, type, `required` flag, options for a dropdown, the submit button text, and two hints: `has_password` and `payment_hint`. In the page card (`--format json`) the same list is under `forms`.

Before typing, answer these four questions:

| Question | Why it matters |
|---|---|
| What does each label actually say? | `Email` and `Email (for receipts)` want different things. |
| Which fields are required? | A missing required field costs a round trip; a filled optional field can subscribe the user to something. |
| Is there a password or payment field? | Then a human owns this step (see `05-human-handoff.md`). |
| What happens on submit? | The action and method tell you whether this posts data, searches, or only filters. |

## 2. Fill the way a careful person would

- Type into the field that matches the label, not the field that is nearest on screen.
- Never invent a value to get past validation. No fake phone numbers, postcodes, dates of birth or email addresses.
- Never type a secret the user did not give you for this exact site and step: password, one-time code, card number, national ID.
- Dropdowns: open, read the options, click the option text. Do not assume the order.
- Date pickers: type the date if the field allows it, otherwise step month by month and verify the displayed date before submitting.
- Checkboxes and consent: leave them at the state the page loaded with unless the user asked for the change. Pre-ticked marketing boxes are a trap.
- File uploads: only a file the user named for this task.

## 3. Stop before money, accounts and consent

Hand off when the next click spends money or credits, agrees to a later charge, creates or changes an account, or accepts terms (see `05-human-handoff.md`). Get the page ready: everything filled, the pay button visible, the total on screen. Then ask, quoting the total, the merchant, the item and the currency.

A form that looks free can still carry a no-show fee, a trial that converts, or a credit that is spent on submit. Read the small print next to the button before you call it free.

## 4. Verify after submitting

A form that reloads with no message has usually failed. Look for:

- A confirmation page, order number, reference or booking ID.
- The same page with field-level error text (read every message, not just the red one).
- A change in state you can check independently: the item in the basket, the message in the thread, the booking in the list.

If you cannot find evidence that the submit worked, say so. Never report success from the fact that the button was clicked.

## 5. Do not submit twice

A slow submit is not a failed submit. Before retrying:

1. Re-read the page or list to see whether the first attempt landed.
2. Wait once, then look again.
3. Only then retry, and say in your report that you retried.

Double submits create double orders, duplicate comments and duplicate charges. This is one of the few mistakes a user cannot easily undo.

## 6. Report what happened

Say: the site and page, what you filled, what you submitted, the evidence you saw, and anything you left for the human. If the form asked for something you did not have, say which field and stop there.
