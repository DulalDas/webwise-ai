---
site: amazon.in
name: Amazon India
category: shopping
country: IN
status: seed
last_verified: 2026-12-03
needs_login: partly
has_api: no
---

# Amazon India (amazon.in)

## Best way in
Product pages are readable by fetch for basic details. Use a browser step for price and delivery.

## Useful URLs
- `https://www.amazon.in/dp/<ASIN>`: product page
- `https://www.amazon.in/s?k=<query>`: search results

## Reading tips
Price, delivery date and seller depend on the PIN code set on the page. Say which PIN you used. Check the seller name, rating count, return policy line and the "Sold by / Ships from" text. Variants (size, colour) change the price.

## Known problems
Bot checks appear after many requests. Stop and hand off. Prices can differ between fetch and browser.

## Human steps
Login, OTP, address choice and Place Order.

## Safety notes
Never pay outside the site. Beware of sellers asking to move chat or payment off-platform.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): home page returned a very small response (about 3.7 KB, probably a bot-check or shell page). Product pages were not tested. Everything else is general knowledge and needs a person to confirm on the live site.
