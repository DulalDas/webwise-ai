---
site: bahn.de
name: Deutsche Bahn
category: travel
country: DE
status: seed
last_verified: 2026-12-03
needs_login: partly
has_api: no
---

# Deutsche Bahn (bahn.de)

## Best way in
Interactive browser step for timetables and fares. Use the official site or app only.

## Useful URLs
- `https://www.bahn.de/`: timetable and tickets

## Reading tips
Times are local (Europe/Berlin). Delays are live and can change. Record the date, the connection and the fare class. Saver and flexible fares have different rules.

## Known problems
Dynamic page. Search results need JavaScript.

## Human steps
Login, passenger details and payment.

## Safety notes
Use only the official domain. Ticket resale sites with higher prices are not the railway.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): home page returned HTTP 200. Everything else is general knowledge and needs a person to confirm on the live site.
