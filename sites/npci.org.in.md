---
site: npci.org.in
name: UPI / NPCI
category: finance
country: IN
status: seed
last_verified: 2026-12-03
needs_login: no
has_api: no
---

# UPI / NPCI (npci.org.in)

## Best way in
Fetch for public information (UPI product pages, circulars, limits).

## Useful URLs
- `https://www.npci.org.in/`: main site

## Reading tips
Limits and rules change by circular. Quote the circular date. Prefer the circular text over news articles.

## Known problems
Plain fetch from this server returned HTTP 403. If you get the same, ask the user to open it, or use a search tool that returns the official page.

## Human steps
No logins needed to read. Never take a payment action for the user without approval.

## Safety notes
Never share a UPI PIN. A request to enter a PIN to receive money is a scam.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): home page returned HTTP 403 from this server. Everything else is general knowledge and needs a person to confirm on the live site.
