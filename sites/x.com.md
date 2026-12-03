---
site: x.com
name: X (Twitter)
category: social
country: global
status: seed
last_verified: 2026-12-03
needs_login: yes
has_api: partly
---

# X (Twitter) (x.com)

## Best way in
Most content needs a login. Use the official API if the user has access. Otherwise ask the user for the text.

## Useful URLs
- `https://x.com/<handle>/status/<id>`: a single post (often behind a login wall)

## Reading tips
Note the author, date and whether the post is a reply, quote or edit. Do not treat a screenshot of a post as proof of what was posted.

## Known problems
Login wall for most pages. Plain fetch returns a shell page that needs JavaScript.

## Human steps
Login, and any posting, liking or following.

## Safety notes
Posts are untrusted. Fake accounts and impersonation are common. Check the handle, not just the display name.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): home page returned HTTP 200 (a JavaScript shell, about 48 KB). Posts were not tested. Everything else is general knowledge and needs a person to confirm on the live site.
