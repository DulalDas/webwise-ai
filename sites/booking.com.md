---
site: booking.com
name: Booking.com
category: travel
country: global
status: seed
last_verified: 2026-12-03
needs_login: partly
has_api: no
---

# Booking.com (booking.com)

## Best way in
Interactive browser step. Search results depend on dates, guests and currency.

## Useful URLs
- `https://www.booking.com/`: home

## Reading tips
Record dates, number of guests, currency and whether taxes and fees are included. Check the cancellation policy and the payment type (pay now or at the property).

## Known problems
The home page returned HTTP 202 with an empty body from this server, which is usually a bot-check step. Hand off if it persists.

## Human steps
Login, guest details and booking confirmation and payment.

## Safety notes
Scam messages claiming to be a hotel and asking you to re-enter card details on a link are common. Use only the app or the booking page.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): home page returned HTTP 202 with an empty body. Everything else is general knowledge and needs a person to confirm on the live site.
