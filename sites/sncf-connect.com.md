---
site: sncf-connect.com
name: SNCF Connect
category: travel
country: FR
status: seed
last_verified: 2026-12-03
needs_login: partly
has_api: no
---

# SNCF Connect (sncf-connect.com)

## Best way in
Interactive browser step. The site is available in several languages.

## Useful URLs
- `https://www.sncf-connect.com/`: tickets and timetables

## Reading tips
Times are local (Europe/Paris). Record the fare type and whether it is exchangeable or refundable.

## Known problems
Plain fetch from this server returned HTTP 403 with a small page.

## Human steps
Login, passenger details and payment.

## Safety notes
Use the official site or app only.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): home page returned HTTP 403 from this server. Everything else is general knowledge and needs a person to confirm on the live site.
