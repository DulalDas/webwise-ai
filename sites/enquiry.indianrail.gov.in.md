---
site: enquiry.indianrail.gov.in
name: Indian Railways enquiry (NTES)
category: travel
country: IN
status: seed
last_verified: 2026-12-03
needs_login: no
has_api: no
---

# Indian Railways enquiry (NTES) (enquiry.indianrail.gov.in)

## Best way in
Interactive browser step. Used for live train running status, PNR status and schedules.

## Useful URLs
- `https://enquiry.indianrail.gov.in/mntes/`: National Train Enquiry System

## Reading tips
Check the timestamp of the status shown. Running status is a live estimate and can be delayed. PNR status: read the current status and the booking status separately. Never state a chance of confirmation as fact.

## Known problems
The server did not respond to a plain request from this server (connection failed). It may be slow, may block some networks, or may be down. Retry later and say so.

## Human steps
CAPTCHA may appear on PNR or train-status forms.

## Safety notes
Use only the official domain. Do not enter payment details here: this site has no payment.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): the connection failed (no HTTP response) from this server. Everything else is general knowledge and needs a person to confirm on the live site.
