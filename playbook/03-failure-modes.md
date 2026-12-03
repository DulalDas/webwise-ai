# Failure-mode checklist

Format: symptom, likely cause, what to do.

## Content problems
- **Page is blank or says "Loading..."**: JavaScript rendering. Wait for network idle, then read again. Use a browser step if plain fetch cannot see it.
- **Text is there in the browser but not in your fetch**: client-side rendering. Look for the JSON call behind it, or use a browser.
- **Only the first 10 items appear**: pagination or infinite scroll. Scroll or page until the count stops growing.
- **Content inside an iframe is missing**: read the iframe URL directly or switch frame context.
- **Content in shadow DOM is missing**: use a tool that pierces shadow roots, or read the accessibility tree.
- **Lazy-loaded images/sections**: scroll the element into view and wait.
- **Tabs, accordions, "Read more"**: the hidden text may be in the DOM already, or may need a click. Check before clicking.
- **Different content for you than for the user**: location, language, A/B test, or logged-in state. Report the conditions.

## Overlays and interruptions
- **Cookie banner blocks everything**: choose the least-permissive option ("Reject all" or "Necessary only") unless the user said otherwise. Re-read the page after it closes.
- **Newsletter or app-install pop-up**: close it with its X. Do not enter an email address.
- **Age or region gate**: report it. Do not enter false details.

## Access problems
- **HTTP 403 / "Access denied" / bot check**: you were blocked. Do not hammer the site or fake headers. Try an official API, or ask the user to open it.
- **HTTP 429**: slow down and honour `Retry-After`.
- **CAPTCHA**: hand off to the human.
- **Login wall or paywall**: report it. Do not bypass it.
- **Session expired mid-task**: the form data may be lost. Re-check the state, then ask the user to sign in again.
- **HTTP 404**: check for a typo, a trailing slash, a moved page. Try the site search or the Wayback Machine for old pages, and say which source you used.
- **HTTP 5xx or timeouts**: retry twice with a delay, then report the site as down. Do not report a timeout as "no results".

## Action problems
- **Click did nothing**: element covered by an overlay, not yet enabled, or the page changed. Re-read the page, then retry once.
- **Button clicked twice by accident**: you may have submitted twice. Check the order or message list before doing anything else.
- **Dropdown will not select**: custom widget. Open it, read the options, click the option text.
- **Date picker**: type the date if the field allows it, otherwise navigate month by month and verify the displayed date.
- **Popup window or new tab opened**: switch to it, finish, switch back.
- **File download did not start**: check the downloads list, a blocked-popup notice, or a "Generate" step.

## Loops and drift
- **You repeat the same action 3 times with no change**: stop. Describe the state and try a different method or ask the human.
- **You reached a page that is not what the task needs**: go back to the last known good URL.
- **The task has grown beyond what was asked**: re-read the original request and stop doing the extras.

## Reporting failures
Say what you tried, what you saw (error text, status code), and what you suggest next. A clear failure report is better than a guess.
