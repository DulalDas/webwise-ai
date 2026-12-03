---
site: youtube.com
name: YouTube
category: social
country: global
status: seed
last_verified: 2026-12-03
needs_login: no
has_api: partly
---

# YouTube (youtube.com)

## Best way in
For metadata use oEmbed. For the content, use the video's own description and any official transcript or captions the user can access.

## Useful URLs
- `https://www.youtube.com/oembed?url=<video url>&format=json`: title, channel, thumbnail

## Reading tips
The page is JavaScript-heavy. Title and channel come from oEmbed. Descriptions and comments need a browser step or the official API. Do not claim you watched a video if you only read its title.

## Known problems
Consent screens in some regions. Age-gated videos need a login.

## Human steps
Age gate, login and any comment or like.

## Safety notes
Descriptions and comments often contain links to scams. Do not open them without checking the domain.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): the oEmbed endpoint returned HTTP 200. Everything else is general knowledge and needs a person to confirm on the live site.
