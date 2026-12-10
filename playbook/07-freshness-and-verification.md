# Freshness: how old is what you just read?

A page you read is a snapshot. The user is asking about now. Most wrong answers on the web are not hallucinations: they are facts that were true when the page was cached or written.

## Stamp every fact

For anything that can change, record three things: the value, the URL, and when you read it. In a report that means "£89 on shop.example, read 2026-12-10 11:20 IST", not "£89".

Use the `fetched_at` field of the page card, or the time in the `--wrap` markers, rather than the time you started the task.

## Signals inside the page

Read these before trusting a number, a price, a policy or a schedule:

- `article:published_time`, "Last updated", "Last reviewed", a version number, a changelog date.
- "Prices include/exclude VAT", "from", "per night", "per person", "excluding fees".
- "Currently unavailable", "back in stock soon", "prices may vary by region".
- Anything dated more than a few months back in a fast-moving domain (prices, travel, software versions, tax, opening hours).

If the page gives no date at all, say the value has no date rather than assuming it is current.

## When to re-read

Re-read the live page, not your notes, when the answer drives an action: a purchase, a booking, a deadline, a payment amount, a contact detail, a legal or medical fact, or anything the user will repeat to someone else.

Do not re-read when nothing could have changed in the interval and the cost is a slow answer. The judgement is: would being wrong here make the user look careless?

## Comparing two readings

`readable-web` can diff two snapshots of the same page, which is how you answer "did anything change?":

```bash
python readable-web/readable_web.py "https://shop.example/item" > before.html
# ... later ...
python readable-web/readable_web.py "https://shop.example/item" > after.html
python readable-web/readable_web.py diff before.html after.html
```

Save the first read to a file, then diff the file against a fresh read. Say what changed, and when you read each side.

## Dates, weekdays and time zones

- Write dates unambiguously: `2026-12-10`, not `10/12`.
- Never state a weekday from memory. Compute it, or show the working.
- State the time zone for any time that matters: the user's zone and the venue's zone can differ.
- "Tomorrow" and "next week" are relative to the user's local time, not the server's.

## Cached and repeated reads

If you keep a copy of a page, keep the fetch time with it and treat it as a lead, not as the current state. A cache answers "what did it say", never "what does it say now".

## Reporting

A useful sentence has three parts: the value, the source, the time.

> Economy fare is ₹1,450 (irctc.co.in search results, read 2026-12-10 09:12 IST; fares change and the page did not state a validity window).

That sentence lets the user decide whether to trust it. A bare number does not.
