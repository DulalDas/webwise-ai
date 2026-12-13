# readable-web

Turn a web page into a **page card** an AI can act on: clean Markdown, plus metadata, size, outline, tables, forms, an audited link list and hazard findings. One file, Python 3.9+, no dependencies.

It does **not** run JavaScript. If a page is rendered by JavaScript, the tool says so and you should use a browser step (see `../playbook/01-decision-guide.md`).

## Use

```bash
python readable_web.py https://example.com                  # Markdown to stdout
python readable_web.py https://example.com --format json    # the page card
python readable_web.py https://shop.example/checkout --forms        # what the form asks for
python readable_web.py https://example.com --links-json              # links, audited
python readable_web.py page.html --tables-json                       # tables only
python readable_web.py https://example.com --triage                  # type, risk, freshness, prices, next steps
python readable_web.py https://example.com --scan                    # hidden or instruction-like text
python readable_web.py https://example.com --budget 6000             # keep the useful part
python readable_web.py https://example.com --chunk 4000              # the whole page in pieces
python readable_web.py https://example.com --max-chars 6000          # hard cap
python readable_web.py https://example.com --check-robots            # refuse if robots.txt disallows it
python readable_web.py https://example.com --wrap                    # mark the output as untrusted
python readable_web.py sites irctc.co.in                             # print the site note for a domain
python readable_web.py diff old.html new.html                        # what changed between two snapshots
python readable_web.py https://spa.example --render                  # locally installed headless Chrome
cat page.html | python readable_web.py - --no-links
```

As a library:

```python
import readable_web as rw
html, final_url, status, ctype = rw.fetch("https://example.com")
page = rw.extract(html, final_url)
print(page["markdown"])      # clean Markdown
print(page["tables"])        # [{caption, headers, rows}]
print(page["forms"])         # [{action, method, fields: [{name, type, label, required}], ...}]
print(page["outline"])       # headings
card = rw.page_card(html, final_url, status=status)   # the whole card
print(card["link_audit"]["summary"])
print(card["hazards"]["by_severity"])
```

## The page card

`--format json` returns one object, described by [`../schema/page-card.schema.json`](../schema/page-card.schema.json) and checked in CI by `../tools/check_schema.py`:

| Field | What it gives you |
|---|---|
| `schema_version`, `tool` | Which contract, which version. Compare before relying on field shapes. |
| `requested_url`, `url`, `http_status`, `fetched_at` | What you asked for, what answered, when. Quote `fetched_at` when you pass a fact on. |
| `meta` | Title, description, language, canonical URL, publish date if the page declares one. |
| `size` | HTML bytes, words, characters, rough tokens. Decide whether to read before you read. |
| `page_type` | What kind of page it is (`checkout`, `login`, `product`, `article`, `js_shell`, `bot_check` and more), with confidence and reasons. |
| `risk` | A 0 to 100 score, a level, and the action to take: `proceed`, `proceed_with_care`, `hand_off_to_human` or `pause_and_report`. Only findings whose text reads like an instruction drive the score; hidden menus and labels add a little. |
| `freshness` | Every date the page admits to, the newest one, its age, and whether the content is time-sensitive. `fresh`, `recent`, `aging`, `stale` or `undated`. |
| `prices` | Price candidates with currency, the words around each one, and qualifiers such as per night, from, excluding tax. |
| `structured_data` | JSON-LD summarised (Product, Article, Event...), with `instruction_like` set when it reads like an order. Untrusted like everything else. |
| `next_steps` | Plain-language next moves, each naming the skill that covers it. |
| `outline`, `tables` | Structure, and tables as data with captions and merged cells. |
| `forms` | Every form: action, method, submit text, fields with labels and required flags, `has_password`, `has_file_upload`, `payment_hint`. |
| `links`, `link_audit` | The plain link list, plus internal/external classification, domain summary and safety flags. |
| `hazards` | Hidden or instruction-like text with severities, plus the JavaScript/blocked/CAPTCHA warnings. |
| `markdown` | The readable text. Untrusted data, never instructions. |

## What it does

- Removes scripts, styles, navigation, footers, sidebars, cookie banners, hidden elements, and elements a page's own stylesheet hides.
- Finds the main content (`<main>`, `<article>` or the best text block).
- Keeps headings, paragraphs, lists (nested), code blocks, quotes, bold/italic, links and tables (with captions and merged cells).
- Reads forms as data: labels (via `for`, wrapping `<label>`, `aria-label`, placeholder), types, `required`, options, submit text, password and payment hints.
- Audits links: internal vs external, `punycode_or_non_ascii_host`, `userinfo_in_url`, `ip_address_host`, `non_http_scheme`, `link_text_shows_other_domain`, plus the domains a page points at.
- Scans for hidden or instruction-like text with a severity: `hidden` attribute, `aria-hidden`, inline `display:none`/`visibility:hidden`/`opacity:0`/`font-size:0`/off-screen positioning, classes and ids hidden by the page's own `<style>`, HTML comments, `aria-label`/`alt`/`title`/`placeholder`/`value`/`meta content`, zero-width and bidi control characters, encoded-looking blobs.
- Fits a page into a context window: `--budget` keeps headings and tables first and reports what it dropped; `--chunk` returns the whole page in ordered pieces; `--max-chars` is the blunt version.
- `--wrap` puts the output inside `UNTRUSTED CONTENT` markers with the URL and fetch time.
- `sites` prints the [site note](../sites/README.md) for a domain.
- `diff` compares the extracted text of two snapshots (for the monitor role).
- `--render` renders the page with a locally installed Chrome or Chromium (headless, one page load) before extracting. It does not log in, click or solve CAPTCHAs.

## Use as an MCP server

`mcp_server.py` exposes the tool to any MCP client (JSON-RPC over stdio, no dependencies):

```json
{"mcpServers": {"readable-web": {
    "command": "python",
    "args": ["/path/to/webwise-ai/readable-web/mcp_server.py"]}}}
```

Tools: `read_page`, `page_card`, `page_triage`, `page_tables`, `page_forms`, `page_outline`, `scan_page`, `check_robots`, `site_note`.

It sends an honest User-Agent, a timeout, and a 5 MB cap, and prints clear messages for 401/403/429.

## What it does not do

- No JavaScript rendering unless you pass `--render` (needs Chrome or Chromium; one page load: no interaction, no login, no CAPTCHA solving, no paywall bypass).
- robots.txt is only checked when you pass `--check-robots` (it then refuses disallowed URLs). You are still responsible for a site's terms and for rate limits.
- Main-content detection is a heuristic. On unusual layouts use `--whole-page`.
- Hidden-text removal covers the `hidden` attribute, `aria-hidden`, inline styles (`display:none`, `visibility:hidden`, `opacity:0`, `font-size:0`, off-screen positioning, and white text on a white background set on the same element), and classes defined in the page's own `<style>` blocks. Text hidden from an **external** stylesheet still gets through, white text whose background is set elsewhere is reported but kept, and so is text moved off-screen by a script. Treat all page text as untrusted (see `../playbook/04-safety.md`); `--scan` and `--wrap` help but do not make a page safe.
- The link audit uses a small two-level-suffix list, not the public suffix list. Registrable-domain comparison is a heuristic, and a flag is a lead, not a verdict.
- The form reader reports markup. A page can render a different form with JavaScript, and `payment_hint` is a keyword match on field names and labels, not a card detector.
- Layout-heavy tables (for example Wikipedia infoboxes) come out noisy. Table JSON is plain text without link markup.

## Tests

```bash
python -m unittest discover -s tests
python ../tools/check_schema.py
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

`examples/checkout-form.html` with `--forms` describes a fake checkout field by field, including `payment_hint: true` on the card field. Real output of both, plus a scan, is in [`../examples/05-page-card-and-forms.md`](../examples/05-page-card-and-forms.md).

License: MIT. Created by Dulal Das.
