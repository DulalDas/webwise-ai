---
site: incometax.gov.in
name: Income Tax portal
category: government
country: IN
status: seed
last_verified: 2026-12-03
needs_login: yes
has_api: no
---

# Income Tax portal (incometax.gov.in)

## Best way in
Human-led for anything after login. Public pages (guides, due dates) can be read by fetch.

## Useful URLs
- `https://www.incometax.gov.in/iec/foportal/`: portal home

## Reading tips
Use public pages for rules and dates, and quote the page date. For filing, the user must confirm every figure.

## Known problems
Heavy JavaScript app after login. Maintenance windows appear around due dates.

## Human steps
Login, OTP, e-verification, final submission and any payment.

## Safety notes
The department does not ask for card details, PINs or OTPs by call, email or SMS. Check that the domain ends in `.gov.in`.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): portal home returned HTTP 200. Everything else is general knowledge and needs a person to confirm on the live site.
