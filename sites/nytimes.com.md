---
site: nytimes.com
name: The New York Times
category: news
country: US
status: seed
last_verified: 2026-12-03
needs_login: partly
has_api: partly
---

# The New York Times (nytimes.com)

## Best way in
Free pages and headlines are readable. Full articles are behind a paywall for many readers. The official APIs need a key.

## Useful URLs
- `https://www.nytimes.com/`: front page

## Reading tips
If you only see the first paragraphs, say the article is paywalled. Do not guess the rest. Ask the user for the text if they have access.

## Known problems
Plain fetch from this server returned HTTP 403. Do not try to get around the paywall or the block.

## Human steps
Subscriber login.

## Safety notes
Do not summarise a paywalled article from memory or from a snippet as though you read it.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): home page returned HTTP 403 from this server. Everything else is general knowledge and needs a person to confirm on the live site.
