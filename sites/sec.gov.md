---
site: sec.gov
name: SEC EDGAR
category: finance
country: US
status: seed
last_verified: 2026-12-03
needs_login: no
has_api: yes
---

# SEC EDGAR (sec.gov)

## Best way in
Use the EDGAR data APIs and filing index with a descriptive User-Agent.

## Useful URLs
- `https://data.sec.gov/submissions/CIK<10-digit CIK>.json`: filings list for a company
- `https://www.sec.gov/edgar/search/`: search page (browser step)

## Reading tips
Quote the form type (10-K, 10-Q, 8-K), the filing date and the period covered. Numbers in filings are in the units the filing states (often thousands).

## Known problems
The SEC asks automated clients to send a User-Agent that identifies them and to stay under its rate limit. Anonymous or too fast requests get blocked. The search page returned HTTP 403 to a plain fetch from this server.

## Human steps
None for public data.

## Safety notes
Do not present filings as investment advice.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): the search page returned HTTP 403 from this server. The data API was not tested. Everything else is general knowledge and needs a person to confirm on the live site.
