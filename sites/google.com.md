---
site: google.com
name: Google Search
category: search
country: global
status: seed
last_verified: 2026-12-03
needs_login: no
has_api: no
---

# Google Search (google.com)

## Best way in
Use a search API or search tool you are given. Do not scrape results pages.

## Useful URLs
- `https://www.google.com/search?q=<query>`: results page (not for automated scraping)

## Reading tips
Read the page you land on, not only the snippet. Snippets can be wrong or out of date.

## Known problems
Automated requests trigger CAPTCHAs and blocks. Do not try to defeat them.

## Human steps
CAPTCHA and consent screens.

## Safety notes
Ads can look like results. Check the domain before opening or entering anything.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): not tested. Automated access to the results page is against Google's terms, so it was not tried. Everything else is general knowledge and needs a person to confirm on the live site.
