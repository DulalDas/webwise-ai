---
site: amazon.com
name: Amazon (US)
category: shopping
country: US
status: seed
last_verified: 2026-12-03
needs_login: partly
has_api: no
---

# Amazon (US) (amazon.com)

## Best way in
Interactive browser step for price and delivery. Product details are partly readable by fetch.

## Useful URLs
- `https://www.amazon.com/dp/<ASIN>`: product page
- `https://www.amazon.com/s?k=<query>`: search

## Reading tips
Price, delivery date and availability depend on the delivery ZIP code. Say which one you used. Record the seller ("Ships from / Sold by"), the variant and the return policy.

## Known problems
The home page returned a very small response (about 3.8 KB, likely a bot-check or shell page). Other Amazon country sites behave similarly. Do not retry in a loop.

## Human steps
Login, 2-step verification, address choice and Place Order.

## Safety notes
Never pay or chat outside the site. Check reviews for patterns of fake reviews before relying on a rating.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): home page returned HTTP 200 but only about 3.8 KB. Everything else is general knowledge and needs a person to confirm on the live site.
