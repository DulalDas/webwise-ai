---
site: passportindia.gov.in
name: Passport Seva
category: government
country: IN
status: seed
last_verified: 2026-12-03
needs_login: partly
has_api: no
---

# Passport Seva (passportindia.gov.in)

## Best way in
Human-led for applications and appointments. Fetch public pages for fees and document lists.

## Useful URLs
- `https://www.passportindia.gov.in/`: home

## Reading tips
Check the date on fee and document lists. Appointment slots change quickly: report the time you read them.

## Known problems
The home page returned a very small response (about 850 bytes) to a plain fetch, so it probably redirects or needs JavaScript. Use a browser step.

## Human steps
Login, application submission, appointment booking and payment.

## Safety notes
Use only the official domain. Fake passport appointment sites that charge extra fees are common.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): home page returned HTTP 200 but only about 850 bytes. Everything else is general knowledge and needs a person to confirm on the live site.
