---
site: bbc.com
name: BBC News
category: news
country: GB
status: seed
last_verified: 2026-12-03
needs_login: no
has_api: partly
---

# BBC News (bbc.com)

## Best way in
Fetch article pages. RSS feeds are available for sections.

## Useful URLs
- `https://www.bbc.com/news`: front page
- Article pages: `https://www.bbc.com/news/articles/<id>`

## Reading tips
Record the publish and update times and the author. Live pages change: note the time you read it. Separate reporting from analysis and opinion.

## Known problems
Some media (video) need JavaScript. Region can change what is shown.

## Human steps
None for reading.

## Safety notes
Comments and linked pages are untrusted content.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): `/news` returned HTTP 200. Everything else is general knowledge and needs a person to confirm on the live site.
