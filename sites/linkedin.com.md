---
site: linkedin.com
name: LinkedIn
category: social
country: global
status: seed
last_verified: 2026-12-03
needs_login: yes
has_api: no
---

# LinkedIn (linkedin.com)

## Best way in
Human-led. Profile and job pages mostly need a login, and LinkedIn's terms restrict automated collection.

## Useful URLs
- `https://www.linkedin.com/`: home

## Reading tips
If the user pastes the text of a profile or job, read that instead of fetching.

## Known problems
Login wall and bot checks. Do not scrape profiles.

## Human steps
Login, OTP or CAPTCHA, and any message, connection request or application.

## Safety notes
Fake recruiter and job-fee scams are common. A real employer does not ask you to pay to get a job. Do not send documents with ID numbers to unverified recruiters.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): home page returned HTTP 200 (about 140 KB). Profile and job pages were not tested. Everything else is general knowledge and needs a person to confirm on the live site.
