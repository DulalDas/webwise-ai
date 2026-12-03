---
site: ebay.com
name: eBay
category: shopping
country: global
status: seed
last_verified: 2026-12-03
needs_login: partly
has_api: partly
---

# eBay (ebay.com)

## Best way in
Official API with credentials is the supported way. Otherwise use a browser step.

## Useful URLs
- `https://www.ebay.com/itm/<item id>`: listing page

## Reading tips
Separate the item price, shipping and import charges. Note the condition, seller feedback and whether it is an auction (current bid) or Buy It Now.

## Known problems
Plain fetch from this server returned HTTP 403 with a small block page.

## Human steps
Login, bidding, buying and paying.

## Safety notes
Do not move a deal off the platform. Beware of sellers asking for payment by gift card or bank transfer.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): home page returned HTTP 403 from this server. Everything else is general knowledge and needs a person to confirm on the live site.
