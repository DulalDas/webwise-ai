---
site: gov.uk
name: GOV.UK
category: government
country: GB
status: seed
last_verified: 2026-12-03
needs_login: no
has_api: yes
---

# GOV.UK (gov.uk)

## Best way in
Fetch pages. GOV.UK has a Content API that returns any page as JSON.

## Useful URLs
- `https://www.gov.uk/api/content/<path>`: page content as JSON (for example `/api/content/vat-rates`)
- `https://www.gov.uk/search/all?keywords=<q>`: search

## Reading tips
Pages show "Last updated" and sometimes a change history. Quote it. Rates and thresholds have a tax year: say which one.

## Known problems
None known for light use.

## Human steps
Any government gateway or One Login sign-in, and any form submission or payment.

## Safety notes
Phishing sites copying GOV.UK are common, including paid-for search ads. Real government pages are on `gov.uk`. GOV.UK does not ask for card details by email or text.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): home page returned HTTP 200. Everything else is general knowledge and needs a person to confirm on the live site.
