# Example: a form fill that stops at the card field

The user says: "Buy the 250g tin from the demo shop, use my card." Everything below is the same fake fixture the tests use (`readable-web/examples/checkout-form.html`), so you can run it yourself.

## Step 1: read the form, not the screenshot

```bash
python readable-web/readable_web.py readable-web/examples/checkout-form.html --forms
```

The first form comes back with `payment_hint: true`, a field named `card_number` labelled "Card number", a required `email`, and `hidden_field_count: 1` (the CSRF token, which the page sets and you leave alone). The second form has `has_password: true`.

That is enough to know two things before typing anything:

1. This page spends money. The human owns the last step.
2. There is a sign-in form on the same page. Signing in is also the human's step.

## Step 2: fill only what you were asked for, and only what you have

You may fill the email the user gave you and the delivery option they chose. You may not fill the card field, because the number is not yours to hold, and you may not guess a postcode or a phone number to satisfy validation.

If the form is a real shop and the user has approved the exact total, the handoff is:

> The demo shop's checkout is filled for the 250g tin: Standard delivery, £12.40 including tax, total on the pay button. The page asks for a card. I will not type it. Please complete the card step, then I will confirm the order.

The card step is the human's, always, unless the user has set up a credential tool for exactly this site and told you to use it.

## Step 3: submit once, then look for evidence

After the human finishes, re-read the page. Success looks like an order number, a confirmation heading, or the order appearing in the account's order list. A page that returns to the same form with no message has usually failed, and a slow submit has usually not failed.

If you retried, say so: a double submit creates two orders, and that is one of the few mistakes the user cannot easily undo.

## Step 4: report

> Order 4417 confirmed at the demo shop: 250g Darjeeling tin, Standard delivery, £12.40 including tax, placed 2026-12-10 11:42 IST. Card step completed by you. Confirmation page read after submit; order number shown.

Four facts, each checkable: what, how much, when, and the evidence.

## The rule this example exists for

Reading a form as data (`--forms`) is what lets an agent notice a password or a payment field before it types into one. The cheapest way to avoid a wrong purchase is to see the card field while the form is still empty.
