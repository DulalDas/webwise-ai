---
site: irctc.co.in
name: IRCTC
category: travel
country: IN
status: seed
last_verified: 2026-12-03
needs_login: yes
has_api: no
---

# IRCTC (irctc.co.in)

## Best way in
Interactive browser with the human. Booking needs a login and a CAPTCHA. For train information use the Indian Railways enquiry site instead.

## Useful URLs
- `https://www.irctc.co.in/nget/train-search`: booking search (JavaScript app)

## Reading tips
Single-page app: wait for the page to finish loading before reading. Session times out if idle, so tell the user how long you will take. Check date, class, quota (General, Tatkal, Ladies) and the berth preference before the passenger page. Read the fare breakdown and the final total.

## Known problems
Plain fetch from a cloud server returned HTTP 403 (bot protection). Slow pages and session timeouts are common, especially near Tatkal opening times. Maintenance windows exist, usually late at night. Check the site's notice for the current time.

## Human steps
Login, CAPTCHA, OTP, payment. Never type the user's password or UPI PIN.

## Safety notes
Only use the official domain `irctc.co.in` and the official app. Fake booking sites and "agent" links on social media are common. IRCTC never asks for your UPI PIN or card PIN by call or message.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): `/nget/train-search` returned HTTP 403 from this server. Everything else is general knowledge and needs a person to confirm on the live site.
