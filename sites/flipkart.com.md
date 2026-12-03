---
site: flipkart.com
name: Flipkart
category: shopping
country: IN
status: seed
last_verified: 2026-12-03
needs_login: partly
has_api: no
---

# Flipkart (flipkart.com)

## Best way in
Home page returned content to a plain fetch. Product listings are JavaScript-heavy, so expect to need a browser step.

## Useful URLs
- `https://www.flipkart.com/search?q=<query>`: search results
- Product pages: `https://www.flipkart.com/<slug>/p/<itemid>`

## Reading tips
A login pop-up often appears on first load. Close it with the X, do not sign in unless asked. Prices depend on PIN code. Note bank offers separately from the listed price. Check the seller name and return window.

## Known problems
Login pop-up overlay, lazy-loaded product grids (scroll to load), and occasional bot checks.

## Human steps
Login, OTP, payment, address.

## Safety notes
Do not accept requests to pay by UPI link sent over chat. Pay only inside the checkout.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): home page returned HTTP 200 with a large HTML body. Search and product pages were not tested. Everything else is general knowledge and needs a person to confirm on the live site.
