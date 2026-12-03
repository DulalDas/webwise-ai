---
site: irs.gov
name: IRS
category: government
country: US
status: seed
last_verified: 2026-12-03
needs_login: partly
has_api: no
---

# IRS (irs.gov)

## Best way in
Fetch public pages for forms, instructions and rules.

## Useful URLs
- `https://www.irs.gov/`: home
- `https://www.irs.gov/forms-instructions`: forms and instructions

## Reading tips
Tax rules depend on the tax year. Always state which year the form or page covers. PDFs have a revision date in the footer.

## Known problems
Account pages need identity verification and are human-led.

## Human steps
Account sign-in, identity checks, filing and payment.

## Safety notes
The IRS does not start contact by email, text or social media asking for personal or financial details. Treat such messages as scams.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): home page returned HTTP 200. Everything else is general knowledge and needs a person to confirm on the live site.
