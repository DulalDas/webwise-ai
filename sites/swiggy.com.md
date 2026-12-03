---
site: swiggy.com
name: Swiggy
category: food
country: IN
status: seed
last_verified: 2026-12-03
needs_login: yes
has_api: no
---

# Swiggy (swiggy.com)

## Best way in
Interactive browser with the user's login. Public pages need a location (delivery address) before they show restaurants.

## Useful URLs
- `https://www.swiggy.com/`: home, asks for a location

## Reading tips
Restaurant lists, menus and prices depend on the delivery address and time. Say which address you used. Read the bill: item total, delivery fee, taxes, and the final amount, before any payment.

## Known problems
Plain fetch from this server returned HTTP 403 with an empty body. Menus load by JavaScript.

## Human steps
Login, OTP, address, payment and Place Order. Show the final total and wait for a yes.

## Safety notes
Refund and support scams use fake customer-care numbers found through search. Use only the in-app help or the official site.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): home page returned HTTP 403 from this server. Everything else is general knowledge and needs a person to confirm on the live site.
