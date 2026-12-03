---
site: npmjs.com
name: npm registry
category: developer
country: global
status: seed
last_verified: 2026-12-03
needs_login: no
has_api: yes
---

# npm registry (npmjs.com)

## Best way in
Use the registry endpoint, not the website.

## Useful URLs
- `https://registry.npmjs.org/<package>`: full metadata, all versions
- `https://registry.npmjs.org/<package>/latest`: latest version only
- `https://www.npmjs.com/package/<package>`: the human page

## Reading tips
Use `/latest` for small responses. Read the `repository`, `license` and `time` fields.

## Known problems
Full metadata for popular packages can be very large. Prefer `/latest`.

## Human steps
None for reading.

## Safety notes
Typosquatting and install scripts are real risks. Never run `npm install` for the user without approval.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): the registry endpoint for one package returned HTTP 200 (the website `npmjs.com` itself was not tested). Everything else is general knowledge and needs a person to confirm on the live site.
