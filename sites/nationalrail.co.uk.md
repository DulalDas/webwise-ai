---
site: nationalrail.co.uk
name: National Rail (UK)
category: travel
country: GB
status: seed
last_verified: 2026-12-03
needs_login: no
has_api: no
---

# National Rail (UK) (nationalrail.co.uk)

## Best way in
Fetch public pages for service information. Live journey planning is a browser step.

## Useful URLs
- `https://www.nationalrail.co.uk/`: journey planner and service updates

## Reading tips
Check the live service updates and engineering works for the date. Times are local (Europe/London). Fares come from the train operators and ticket retailers, not from this site.

## Known problems
Journey results are dynamic.

## Human steps
Buying tickets happens on a retailer's site, with login and payment.

## Safety notes
Booking-fee sites that look like official rail sites exist. Check who is selling the ticket.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): home page returned HTTP 200. Everything else is general knowledge and needs a person to confirm on the live site.
