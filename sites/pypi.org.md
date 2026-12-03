---
site: pypi.org
name: PyPI
category: developer
country: global
status: seed
last_verified: 2026-12-03
needs_login: no
has_api: yes
---

# PyPI (pypi.org)

## Best way in
Use the JSON API.

## Useful URLs
- `https://pypi.org/pypi/<package>/json`: versions, release dates, summary, links
- `https://pypi.org/project/<package>/`: the human page

## Reading tips
Check the latest release date, the project links (repo, docs) and whether the project is marked as yanked or deprecated. Do not judge safety by download counts alone.

## Known problems
None known for light use.

## Human steps
None for reading.

## Safety notes
Typosquatted package names exist. Compare the name and the linked repo with the one the user asked for. Never run `pip install` for the user without approval.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): the JSON endpoint returned HTTP 200. Everything else is general knowledge and needs a person to confirm on the live site.
