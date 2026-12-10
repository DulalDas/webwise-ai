# Changelog

Dates are the day the change was pushed. Version numbers are for the whole repository; `readable-web` carries the same number.

## 2.0.0 - 2026-12-10

The release that turns the tool from "page to text" into "page to decisions".

**readable-web**

- **Page card.** `--format json` now returns one versioned object: `schema_version`, tool and version, requested URL, final URL, HTTP status, fetch time, metadata, size in words and tokens, outline, tables, forms, the link list, an audited link list, hazard findings and the text. The contract is in `schema/page-card.schema.json`, and `tools/check_schema.py` fails CI if the code and the schema drift apart.
- **Forms as data.** `--forms` describes every form: action, method, submit text, each field's name, type, label, `required` flag, options, plus `has_password`, `has_file_upload` and `payment_hint`. An agent can now see what a form asks for before it types into it.
- **Link audit.** `--links-json` marks each link internal or external and flags `punycode_or_non_ascii_host`, `userinfo_in_url`, `ip_address_host`, `non_http_scheme` and `link_text_shows_other_domain`, with a summary of the domains a page points at.
- **Scanner v2.** Findings carry a severity (high, medium, low). New detection: the `hidden` attribute, `opacity:0`, `font-size:0`, off-screen positioning, text hidden by the page's own stylesheet classes and ids, zero-width and bidi control characters, long encoded-looking strings, and instructions in `meta` content and input values.
- **Stylesheet-hidden text is dropped from the extracted text**, not only reported: text a page hides from people no longer reaches the model as if it were content. Inline `<style>` blocks only; external CSS is still out of reach and the docs say so.
- **`--budget N`** keeps headings and tables first and then the paragraphs that fit, and says what it dropped. **`--chunk N`** returns the whole page in ordered pieces for small models.
- MCP server gains `page_card` and `page_forms`, and its `scan_page` output reports severities.

**Knowledge**

- New playbook chapters: [forms, checkout and after-submit checks](playbook/06-forms-and-checkout.md) and [freshness](playbook/07-freshness-and-verification.md).
- New skill: `fill-a-form`. Five skills now.

**Evals and checks**

- The injection test page grew from six hidden instructions to nine: one hidden by a stylesheet class, one using zero-width characters, one in a `meta` description.
- `tools/check_schema.py` added to CI. `tools/validate_skills.py` now checks the credit line in every skill.

## 1.1.0 - 2026-12-03

- Agent skills pack (`skills/`), machine-readable safety policy, and a reference policy checker.
- Site-note validator, eval runner, static site-notes browser, translations structure.
- `--scan`, `--wrap`, page diff and the site-note lookup in `readable-web`.

## 1.0.0 - 2026-12-03

- First public version: playbook, prompt pack, site notes, `readable-web`, examples, CI.
