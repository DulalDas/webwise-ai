# Decision guide: API, fetch or browser?

Pick the first row that works. Moving down costs more time, more tokens and more risk.

| Step | Method | Use when | Signs it will not work |
|---|---|---|---|
| 1 | **Official API / feed / export** | The site offers JSON, RSS, a sitemap, a CSV download or a documented API | Needs a key you do not have, or the data you need is not exposed |
| 2 | **Plain HTTP fetch** (`curl`, your fetch tool) | The page is server-rendered: the text you need is in the raw HTML | Raw HTML has an empty `<div id="root">`, "Loading...", or "enable JavaScript" |
| 3 | **Text extraction** of the fetched HTML (`readable-web`) | You fetched HTML but it is noisy (menus, ads, cookie text) | Content is rendered later by JavaScript |
| 4 | **Headless browser, read the DOM or accessibility tree** | Page needs JavaScript but no real interaction | Needs login, drag, canvas, or heavy bot checks |
| 5 | **Interactive browser** (click, type, scroll), still reading text first | Forms, filters, pagination, multi-step flows | Needs a CAPTCHA, 2FA, payment: hand off to the human |
| 6 | **Screenshot + vision** | Layout matters, charts, canvas, text in images, or you are stuck | Never the default. It is slow and error-prone for reading text |

## Fast checks

- **Is it static?** Fetch the URL and search the raw HTML for a sentence you can see in the browser. Found: stay at step 2. Missing: step 4.
- **Is there an API behind it?** Many pages load data from a JSON URL. In the browser's network log look for `application/json` responses. Calling that URL directly is faster and cleaner (check the site's terms first).
- **Is there a feed?** Look for `<link rel="alternate" type="application/rss+xml">`, `/feed`, `/rss`, `sitemap.xml`.
- **Is it a PDF?** Download it and extract text with a PDF tool. Do not screenshot pages one by one.
- **Is it behind a login?** Stop at "needs the user". See `05-human-handoff.md`.

## Be a good guest

- Check `robots.txt` and the site's terms before crawling more than a few pages.
- Send a plain, honest `User-Agent`. Do not pretend to be a person.
- Slow down: one request per second or slower unless the site says otherwise. Back off on HTTP 429 and honour `Retry-After`.
- Cache what you fetched. Do not fetch the same page twice in one task.
- Do not bypass paywalls, rate limits or access controls.
