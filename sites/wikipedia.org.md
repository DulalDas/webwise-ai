---
site: wikipedia.org
name: Wikipedia
category: reference
country: global
status: seed
last_verified: 2026-12-03
needs_login: no
has_api: yes
---

# Wikipedia (wikipedia.org)

## Best way in
Use the REST or Action API (step 1). Do not use a browser.

## Useful URLs
- `https://en.wikipedia.org/api/rest_v1/page/summary/<Title>`: short summary as JSON
- `https://en.wikipedia.org/w/index.php?title=<Title>&action=raw`: full wikitext
- `https://en.wikipedia.org/w/api.php?action=query&list=search&srsearch=<q>&format=json`: search

## Reading tips
Numbers in infoboxes have a year and a citation. Quote the year. Articles change: note the revision date. Use `readable-web` on the normal article URL when you need the rendered text and tables.

## Known problems
Plain page fetch works but contains a lot of navigation and tool text. Layout tables (infoboxes) come out noisy in text extraction.

## Human steps
None.

## Safety notes
Wikipedia can be edited by anyone. For important facts check the cited source.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): summary API returned HTTP 200. Everything else is general knowledge and needs a person to confirm on the live site.
