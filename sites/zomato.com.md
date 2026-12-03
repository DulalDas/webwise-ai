---
site: zomato.com
name: Zomato
category: food
country: IN
status: seed
last_verified: 2026-12-03
needs_login: yes
has_api: no
---

# Zomato (zomato.com)

## Best way in
Interactive browser with the user's login. Needs a delivery location.

## Useful URLs
- `https://www.zomato.com/`: home

## Reading tips
Menus, prices and availability depend on the address and time. Read the full bill before payment.

## Known problems
Plain fetch from this server returned HTTP 403.

## Human steps
Login, OTP, address, payment and placing the order.

## Safety notes
Fake customer-care numbers found through search are a common scam. Use only the in-app help.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): home page returned HTTP 403 from this server. Everything else is general knowledge and needs a person to confirm on the live site.
