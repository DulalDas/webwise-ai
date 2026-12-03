---
site: nominatim.openstreetmap.org
name: OpenStreetMap Nominatim
category: maps
country: global
status: seed
last_verified: 2026-12-03
needs_login: no
has_api: yes
---

# OpenStreetMap Nominatim (nominatim.openstreetmap.org)

## Best way in
Use the geocoding API for a few lookups.

## Useful URLs
- `https://nominatim.openstreetmap.org/search?q=<place>&format=json&limit=1`: place to coordinates
- `https://nominatim.openstreetmap.org/reverse?lat=<lat>&lon=<lon>&format=json`: coordinates to address

## Reading tips
Check `display_name` and `importance` and the country. Ambiguous names (for example Howrah) return several places. Say which one you picked.

## Known problems
The public server has a strict usage policy: at most about one request per second, an identifying User-Agent, no bulk geocoding. Excess use gets blocked.

## Human steps
None.

## Safety notes
Do not send a user's private addresses to a third-party service without telling them.

## How I checked this
Status is seed. On 2026-12-03 only the HTTP status of the URLs below was tested with `curl` from a cloud server (not a home connection): a search query returned HTTP 200. Everything else is general knowledge and needs a person to confirm on the live site.
