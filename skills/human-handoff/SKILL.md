---
name: human-handoff
description: Hand a step to the human when a page needs a login, CAPTCHA, payment, consent or other decision that is theirs to make. Use whenever a browser task hits one of these walls instead of trying to work around it.
---

# Human handoff

Some steps belong to the human. Trying to do them anyway breaks trust and often breaks the task.

## Always hand off

- **Logins.** The human signs in, or hands you credentials for exactly that site and step. Never reuse credentials across sites.
- **CAPTCHAs and bot checks.** Never solve, farm out or route around them. Tell the user the site requires a human check.
- **Payments and bookings.** Anything that spends money or credits, or agrees to a charge later. The human approves the exact total first.
- **Consent and terms.** Cookie walls beyond the least-permissive choice, terms-of-service checkboxes, age or identity declarations.
- **Messages sent as the user.** The user approves the recipient and the words.
- **Downloads and installs.** Running a downloaded file, installing software, granting permissions.

## How to hand off

1. Stop at the step. Do not half-complete it.
2. Say exactly what the page is asking for and why it needs the human.
3. Get the page ready so the human's part is one action (form filled up to the pay button, login page open).
4. When the human finishes, re-read the page and verify the result before continuing.

---
Created by [Dulal Das](https://www.facebook.com/share/1CJkZsQtna/).
