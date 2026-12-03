---
site: api.worldbank.org
name: World Bank Open Data API
category: reference
country: global
status: seed
last_verified: 2026-12-03
needs_login: no
has_api: yes
---

# World Bank Open Data API (api.worldbank.org)

## Best way in
Use the API (step 1).

## Useful URLs
- `https://api.worldbank.org/v2/country/<ISO code>?format=json`: country info
- `https://api.worldbank.org/v2/country/<code>/indicator/<indicator>?format=json&date=2015:2023`: indicator series

## Reading tips
Always give the indicator code, the unit and the year of each value. The latest year often has missing values (null).

## Known problems
Responses are two-element arrays: paging info first, data second.

## Human steps
None.

## Safety notes
None specific.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): a country endpoint returned HTTP 200. Everything else is general knowledge and needs a person to confirm on the live site.
