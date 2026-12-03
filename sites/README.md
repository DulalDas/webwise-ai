# Site notes

A worldwide collection: global platforms, US, UK and EU services, and a growing set of Indian sites that English-language lists usually skip. One Markdown file per website: how an AI should read it, what breaks, and what the human must do.

**Status of the files here:** every file is `status: seed`. They were written from general public knowledge as a starting point and have not been tested step by step on the date shown. Sites change. Check each note against the live site before relying on it, and send a pull request when you verify or fix something. Change `status` to `verified` and set `last_verified` only when you have actually checked.

## Index

| Site | Category | Region | Login | API |
|---|---|---|---|---|
| [GitHub](github.com.md) | developer | global | partly | yes |
| [PyPI](pypi.org.md) | developer | global | no | yes |
| [Stack Overflow](stackoverflow.com.md) | developer | global | no | yes |
| [npm registry](npmjs.com.md) | developer | global | no | yes |
| [SEC EDGAR](sec.gov.md) | finance | US | no | yes |
| [GOV.UK](gov.uk.md) | government | GB | no | yes |
| [OpenStreetMap Nominatim](nominatim.openstreetmap.org.md) | maps | global | no | yes |
| [Hacker News](news.ycombinator.com.md) | news | global | no | yes |
| [Wikipedia](wikipedia.org.md) | reference | global | no | yes |
| [World Bank Open Data API](api.worldbank.org.md) | reference | global | no | yes |
| [arXiv](arxiv.org.md) | reference | global | no | yes |
| [Reddit](reddit.com.md) | social | global | partly | partly |
| [YouTube](youtube.com.md) | social | global | no | partly |
| [IRCTC](irctc.co.in.md) | travel | IN | yes | no |
| [Indian Railways enquiry (NTES)](enquiry.indianrail.gov.in.md) | travel | IN | no | no |

See [CONTRIBUTING.md](../CONTRIBUTING.md) for how to add a site. Run `python tools/validate_sites.py` before you send it.

`index.json` is the machine-readable index of these notes (regenerate it with `python tools/build_site_index.py`), and `python readable-web/readable_web.py sites <domain>` prints the note for a domain.
