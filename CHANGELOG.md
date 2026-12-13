# Changelog

Dates are the day the change was pushed. Version numbers are for the whole repository; `readable-web` carries the same number.

## 2.1.0 - 2026-12-12

**readable-web**

- **Triage.** `--triage` and the MCP tool `page_triage` return a compact summary: page type, risk (score, level, action), freshness, prices, forms, hazards and next steps.
- **Page card 1.1** adds `page_type`, `risk`, `freshness`, `prices`, `structured_data` and `next_steps`. The schema is updated, and `tools/check_schema.py` fails CI when the card's top-level fields drift from it.
- **Risk scoring counts instructions, not hiding.** Only findings whose text reads like an instruction drive the score and `pause_and_report`; hidden menus, accessibility labels and layout wrappers add a little and never pause a task on their own, so an ordinary article reads as `proceed`.
- **Freshness** collects every date signal (meta tags, JSON-LD, labelled text), ignores future dates for age, and says when time-sensitive content is old or undated.
- **Prices** come with their context and qualifiers (per night, from, excluding tax); `$` is marked ambiguous.
- **Scanner:** white-on-white text (reported when it reads like an instruction, and dropped from the extracted text when the element sets both the white colour and the white background), instructions inside JSON-LD, "do not tell the user", exfiltration and role-reset phrasing. Script and style text is no longer scanned as visible text.
- 30 new tests (87 in total).

**Policy, prompts, playbook, evals**

- `policy/safety-policy.json` v2: risk tiers, stop-conditions, untrusted sources, triage-to-action map, and new rules (irreversible actions, sharing data, granting access, exfiltration, fake identity, invented values). `tools/policy_check.py --tiers`.
- Playbook chapters 08 (triage first) and 09 (research and synthesis). Role prompts `researcher` and `data-extractor`. The generic and local-model prompts gain the loop, action tiers and triage.
- Injection test page: twelve traps (JSON-LD, white-on-white, concealment comment added). Honesty cases H5 to H10 and a triage check.

## Skills pack (same release)

The skills pack grows from five short rules sheets into nine operational skills.

**Skills**

- **`web-use-rules` is now the master skill.** It adds the plan, read, act, verify, report loop, a four-tier risk gate, who is allowed to instruct the agent, stop-conditions, and a routing table to every specialist. New `references/report-templates.md` with answer, action, failure, handoff and injection-finding templates.
- **Four new skills:** `extract-data` (schema first, pagination, units, validation), `verify-and-cite` (stamping, source tiers, freshness, cross-checking, claim wording), `recover-from-failure` (symptom triage, retry budget, escalation ladder, loop breaker) and `research-the-web` (framing, triangulation, conflict resolution, stopping, synthesis).
- **Rewritten:** `read-a-page` (page-type table, sizing before reading), `injection-check` (three laws, the surprise test, severity triage, new `references/attack-patterns.md`), `fill-a-form` (field classification table, evidence ladder), `human-handoff` (five-step protocol, making approval real, not over-asking).
- `tools/validate_skills.py` now also checks description length and characters, that every `references/` path exists, and that the master skill routes to every other skill.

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
