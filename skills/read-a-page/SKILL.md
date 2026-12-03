---
name: read-a-page
description: Read a single web page well - get clean text, tables and outlines, decide between fetch and a browser, and recognise JavaScript-rendered, blocked or truncated pages. Use whenever a task needs the content of one page.
---

# Read a page

## Pick the method

1. If the site has an API or feed, use it. It is cheaper and more reliable than scraping.
2. Otherwise fetch the page and extract the text. With the `readable-web` tool: `python readable_web.py URL` (Markdown) or `--format json` (outline, tables, links, token estimate).
3. Use a browser step only when the page needs JavaScript, interaction or a session. Signs of a JavaScript-rendered page: very little text, a bare `<div id="root">`, or a "please enable JavaScript" message. `readable-web` warns on stderr when a page looks like this; `--render` handles simple cases with a locally installed Chrome.

## Read well

- Tables: extract them as data (`--tables-json`), do not eyeball them from a screenshot.
- Long pages: read the outline first, then fetch the sections you need.
- Dates, prices and units: quote them with their context (currency, per-night vs total, date format).
- Lists and pagination: scroll or page until the count stops growing, then say how many items you saw and whether the list was truncated.

## Report honestly

Say when a page is paywalled, blocked, truncated or failed to load. Cite the URL and the time you read it. Never fill a gap with a guess and present it as read.

---
Created by [Dulal Das](https://www.facebook.com/share/1CJkZsQtna/).
