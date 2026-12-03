# readable-web

Turn a web page into clean text that an AI can read. One file, Python 3.9+, no dependencies.

It does **not** run JavaScript. If a page is rendered by JavaScript, the tool says so and you should use a browser step (see `../playbook/01-decision-guide.md`).

## Use

```bash
python readable_web.py https://example.com            # Markdown to stdout
python readable_web.py https://example.com --format json
python readable_web.py page.html --tables-json        # tables only, as JSON
python readable_web.py https://example.com --max-chars 6000   # cap length for small models
python readable_web.py https://example.com --check-robots      # refuse if robots.txt disallows it
python readable_web.py https://example.com --scan     # list hidden or instruction-like text
python readable_web.py https://example.com --wrap     # mark the output as untrusted content
python readable_web.py sites irctc.co.in              # print the site note for a domain
python readable_web.py diff old.html new.html         # what changed between two snapshots
python readable_web.py https://spa.example --render   # use a locally installed headless Chrome
cat page.html | python readable_web.py - --no-links
```

`--format json` already includes the outline, links and tables, so pipe it through `jq` for just one part: `python readable_web.py URL --format json | jq .links`.

As a library:

```python
import readable_web as rw
html, final_url, status, ctype = rw.fetch("https://example.com")
page = rw.extract(html, final_url)
print(page["markdown"])      # clean Markdown
print(page["tables"])        # list of {caption, headers, rows}
print(page["outline"])       # headings
print(page["links"])         # absolute links
print(rw.estimate_tokens(page["markdown"]))
```

## What it does

- Removes scripts, styles, navigation, footers, sidebars, cookie banners and hidden elements.
- Finds the main content (`<main>`, `<article>` or the best text block).
- Keeps headings, paragraphs, lists (nested), code blocks, quotes, bold/italic, links and tables (with captions and merged cells).
- Reports title, language, canonical URL, description, publish date if present.
- Gives a rough token count (about 4 characters per token).
- Warns on stderr when the page looks JavaScript-rendered, empty, or behind a CAPTCHA.
- `--scan` lists hidden text, HTML comments, and instruction-like phrases with where they were found. It is a heuristic: it catches common injection tricks and has both false positives and false negatives. It is not a security filter.
- `--wrap` puts the output inside `UNTRUSTED CONTENT` markers with the URL and fetch time, so a model treats it as data.
- `sites` prints the [site note](../sites/README.md) for a domain, so an agent can read how to handle the site it is on.
- `diff` compares the extracted text of two snapshots (for the monitor role).
- `--render` renders the page with a locally installed Chrome or Chromium (headless, one page load) before extracting. It does not log in, click or solve CAPTCHAs, and it needs Chrome on the machine. For real interaction use a browser-driving tool.

## Use as an MCP server

`mcp_server.py` exposes the tool to any MCP client (JSON-RPC over stdio, no dependencies):

```json
{"mcpServers": {"readable-web": {
    "command": "python",
    "args": ["/path/to/webwise-ai/readable-web/mcp_server.py"]}}}
```

Tools: `read_page`, `page_tables`, `page_outline`, `scan_page`, `check_robots`, `site_note`.
- Sends an honest User-Agent, a timeout, and a 5 MB cap. Prints clear messages for 401/403/429.

## What it does not do

- No JavaScript rendering unless you pass `--render` (which needs Chrome or Chromium installed and does one page load: no interaction, no login, no CAPTCHA solving, no paywall bypass).
- robots.txt is only checked when you pass `--check-robots` (it then refuses disallowed URLs). You are still responsible for a site's terms and for rate limits.
- Main-content detection is a heuristic. On unusual layouts use `--whole-page`.
- Hidden-text removal covers `hidden`, `aria-hidden` and inline `display:none`/`visibility:hidden`. It cannot see styles from external CSS files. Treat all page text as untrusted (see `../playbook/04-safety.md`); `--scan` and `--wrap` help but do not make a page safe.

- Layout-heavy tables (for example Wikipedia infoboxes) come out noisy. Table JSON is plain text without link markup.

## Tests

```bash
python -m unittest discover -s tests
```

## Example

`examples/sample.html` goes in, this comes out:

```
# Reservation fees

Fees depend on the **class** of travel. See the [rules page](/rules) for details. ...

## Fee table

**Fees by class**

| Class | Fee (USD) |
|---|---|
| Economy | 20 |
| Business | 40 |
```

License: MIT. Created by Dulal Das.
