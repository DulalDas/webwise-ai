---
site: airbnb.com
name: Airbnb
category: travel
country: global
status: seed
last_verified: 2026-12-03
needs_login: partly
has_api: no
---

# Airbnb (airbnb.com)

## Best way in
Interactive browser step. The page is a large JavaScript app.

## Useful URLs
- `https://www.airbnb.com/`: home

## Reading tips
Record dates, guests, currency, cleaning and service fees, and the total before tax. Read the cancellation policy and the house rules.

## Known problems
The home page loads as a large JavaScript shell. Prices differ by display currency and are shown per night by default.

## Human steps
Login, identity checks, booking and payment.

## Safety notes
Never pay or message outside Airbnb. Requests to pay by bank transfer or to "verify" on another site are scams.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): home page returned HTTP 200 (about 600 KB of JavaScript shell). Everything else is general knowledge and needs a person to confirm on the live site.
