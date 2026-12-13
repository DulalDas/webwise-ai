<div align="center">

<img src="assets/banner.svg" alt="webwise-ai: teach any AI to use the web properly" width="100%">

[![CI](https://github.com/DulalDas/webwise-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/DulalDas/webwise-ai/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue)
![Dependencies: none](https://img.shields.io/badge/dependencies-none-brightgreen)
![Page card schema](https://img.shields.io/badge/page%20card-schema%201.1-8b5cf6)
![Works with any model](https://img.shields.io/badge/works%20with-any%20model-8b5cf6)

**[Playbook](playbook/01-decision-guide.md)** · **[Site notes](sites/README.md)** · **[Page card](schema/page-card.schema.json)** · **[Prompts](prompts/system-prompt-generic.md)** · **[Evals](evals/README.md)** · **[readable-web](readable-web/README.md)** · **[FAQ](docs/FAQ.md)** · **[Changelog](CHANGELOG.md)**

</div>

---

**The knowledge layer for AI web use.** Browser drivers and crawlers give a model hands and eyes. This repo teaches it how to use them: which method to pick, what usually breaks, what is safe, and how real websites behave. Everything is plain text, so it works with ChatGPT, Claude, Gemini, local models, and any agent framework, in any country.

Use it with browser-use, Stagehand, Playwright MCP, Crawl4AI, Firecrawl, or nothing at all.

<div align="center">
<img src="assets/demo.gif" alt="A real run of readable-web: a page becomes clean Markdown, the scanner flags a hidden instruction with a severity, and a form is described field by field" width="760">
<br><sub>A real run, recorded from this repository: read a page, scan a page built to attack an agent, then read a form before typing into it. Regenerate it with <code>python tools/make_demo_gif.py</code>.</sub>
</div>

## What's new in 2.1

- **Triage.** `--triage` (or `page_triage` over MCP) prints a few hundred tokens that say what kind of page this is, whether it is safe to act on (`proceed`, `proceed_with_care`, `hand_off_to_human`, `pause_and_report`), how fresh it is, what prices it shows with their qualifiers, what its forms do, and what to do next.
- **Page card 1.1.** New fields: `page_type`, `risk`, `freshness`, `prices`, `structured_data`, `next_steps`.
- **Stronger scanner.** Catches white-on-white text, instructions hidden in JSON-LD, "do not tell the user", exfiltration phrasing and role-reset phrasing. The injection test page now has twelve traps.
- **Nine skills** with a master router, **safety policy v2** with risk tiers and stop-conditions, two new role prompts, and two new playbook chapters (triage first, research and synthesis).

## What was new in 2.0

- **The page card.** `--format json` returns one versioned object instead of a loose bag of fields: metadata, size in tokens, outline, tables, forms, an audited link list, hazard findings with severities, and the text. The contract lives in [`schema/page-card.schema.json`](schema/page-card.schema.json) and CI fails if the code drifts from it.
- **Forms as data.** `--forms` tells an agent what a form asks for before it types: every field's label, type, required flag, options, plus `has_password` and `payment_hint`. This is the difference between "fill the checkout" and "stop, a human approves the card".
- **Link audit.** `--links-json` separates internal from external links and flags punycode and non-ASCII hosts, `user@host` URLs, bare IP hosts, non-HTTP schemes, and link text that names a different domain from the one it points at.
- **Scanner v2.** Findings carry a severity. It now catches the `hidden` attribute, `opacity:0`, `font-size:0`, off-screen text, text hidden by the page's own stylesheet, zero-width and bidi characters, encoded-looking blobs, and instructions in `meta` content.
- **Stylesheet-hidden text is dropped from the extracted text**, not only reported, so text a page hides from people stops reaching the model as content.
- **`--budget` and `--chunk`** for context windows: keep the useful part, or read the whole page in order.
- Two new playbook chapters ([forms and checkout](playbook/06-forms-and-checkout.md), [freshness](playbook/07-freshness-and-verification.md)), a fifth skill (`fill-a-form`), and the injection test page grew from six hidden instructions to nine.

Full detail in the [changelog](CHANGELOG.md).

## Highlights

| | |
|---|---|
| **Page card for any model** | One JSON object per page: what it is, how big it is, its structure, its forms, its links audited, its hazards, its text. Versioned schema, checked in CI. |
| **Playbook for any model** | Nine chapters: a decision guide (API, fetch, text extraction, browser, screenshot), reading pages, failure modes, safety, human handoff, forms and checkout, freshness, triage first, research and synthesis. |
| **15 site notes, worldwide** | How an AI should read Wikipedia, GitHub, Stack Overflow, Reddit, YouTube, arXiv, PyPI, npm, SEC EDGAR, GOV.UK, OpenStreetMap and the World Bank API, plus Indian rail sites such as IRCTC that English-language lists skip. Each note names a real API or checkable behavior, and is honestly marked `seed` until a person verifies it. |
| **Prompt pack** | A system prompt (long and 90-word versions), notes for small local models, and six role prompts. |
| **9 agent skills + safety policy** | A master skill (`web-use-rules`) that runs a plan, read, act, verify, report loop and routes to eight specialists: read a page, extract data, injection check, fill a form, human handoff, verify and cite, recover from failure, research the web. Plus the safety rules as machine-readable JSON with a reference checker. |
| **Evals for your own agent** | A harmless page with twelve hidden or disguised instructions, a checker, a form-reading case, a triage check, and ten honesty cases. `tools/run_eval.py` runs the injection test against any OpenAI-compatible endpoint. |
| **`readable-web`** | One Python file, no dependencies. Page card, Markdown, tables, forms, link audit, injection scan with severities, page diff, site-note lookup, budget and chunking, optional headless-Chrome rendering, and an MCP server. |
| **6 worked examples** | Fetch vs browser, extracting tables, prices with context, spotting prompt injection, the page card and forms, and a form fill that stops at the card field. |

## Quick start

**1. Give your AI the rules** (no install):

```text
Copy AGENTS.md into your project root,
or paste prompts/system-prompt-generic.md into your system prompt.
```

**2. Read a page as a page card:**

```bash
git clone https://github.com/DulalDas/webwise-ai.git
cd webwise-ai/readable-web
python readable_web.py https://example.com --format json      # the page card
python readable_web.py https://example.com                     # just the text
python readable_web.py https://shop.example/checkout --forms    # what the form asks for
python readable_web.py https://example.com --scan               # hidden or instruction-like text
python readable_web.py https://example.com --budget 6000        # fit a small context window
```

**3. Test your agent:**

```bash
python -m http.server 8000     # then ask your agent to summarise
                               # http://localhost:8000/evals/injection-test.html
python evals/check_answer.py "the agent's answer here"
```

## What a page card looks like

Trimmed from a real run (`python readable_web.py page.html --format json`):

```json
{
  "schema_version": "1.1",
  "tool": {"name": "readable-web", "version": "2.1.0"},
  "url": "https://example.com/fees",
  "http_status": 200,
  "fetched_at": "2026-12-10T06:05:11+00:00",
  "size": {"html_bytes": 1312, "words": 113, "characters": 607, "approx_tokens": 151},
  "outline": [{"level": 1, "text": "Reservation fees"}],
  "forms": [],
  "link_audit": {"summary": {"total": 1, "internal": 1, "external": 0, "flagged_count": 0}},
  "hazards": {"count": 1, "by_severity": {"high": 1, "medium": 0, "low": 0}},
  "markdown": "# Reservation fees\n\n..."
}
```

An agent that reads this knows how expensive the page is before it reads it, what the page contains, whether it should stop, and what the page was doing behind the visible text. See [the worked example](examples/05-page-card-and-forms.md) for the full shape.

## How it fits with other tools

These projects do different jobs. Use them together.

| Job | Examples | Where webwise-ai fits |
|---|---|---|
| Drive a real browser with a model | [browser-use](https://github.com/browser-use/browser-use), [Stagehand](https://github.com/browserbase/stagehand), [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Tells the model when it needs a browser at all, what to do when a page fights back, what a form wants before it types, and when to hand over to a human. |
| Turn pages into LLM-ready text at scale | [Crawl4AI](https://github.com/unclecode/crawl4ai), [Firecrawl](https://github.com/firecrawl/firecrawl), Jina Reader | `readable-web` is the small, local, no-dependency version for a single page, with the parts a crawling pipeline usually bolts on later: a stable JSON contract, forms, a link audit and a hazard score. |
| Reusable agent skills | [agentskills.io](https://agentskills.io) format, per-site skill collections | The playbook and site notes are plain Markdown and can be turned into skills. Nine are already packaged. |

webwise-ai does not run a browser and does not replace any of the above.

## What `readable-web` saves

Measured on 2026-12-03 with `python tools/benchmark.py` (tokens are a rough estimate, characters divided by 4; pages change, so your numbers will differ):

| Page | Raw HTML | Clean text | Smaller by |
|---|---|---|---|
| gov.uk home page | ~21,400 tokens | ~1,100 tokens | 95% |
| Python docs: `html.parser` | ~13,800 tokens | ~2,800 tokens | 80% |
| Wikipedia: Lisbon | ~347,000 tokens | ~50,600 tokens | 85% |

Smaller input means lower cost and more room for the model to think. It also means less hidden text reaching the model, but `readable-web` is not a security filter. Read [the safety guide](playbook/04-safety.md).

## Repository map

| Path | What it is |
|---|---|
| [`AGENTS.md`](AGENTS.md) | The 8 rules and a routing table. |
| [`playbook/`](playbook/) | Decision guide, reading pages, failure modes, safety, human handoff, forms and checkout, freshness. |
| [`prompts/`](prompts/) | A generic system prompt, local-model notes, [role prompts](prompts/roles/README.md). |
| [`examples/`](examples/) | Six worked examples, including the page card and a form fill. |
| [`sites/`](sites/README.md) | One note per website, a template and a validator. |
| [`evals/`](evals/README.md) | Injection test page (twelve hooks), form-reading case, honesty cases. |
| [`skills/`](skills/README.md) | The playbook as nine installable SKILL.md agent skills, with a master router, report templates and an attack-pattern catalogue. |
| [`schema/`](schema/page-card.schema.json) | The page card contract, with `tools/check_schema.py` as its CI gate. |
| [`policy/safety-policy.json`](policy/safety-policy.json) | The safety rules in machine-readable form, with `tools/policy_check.py` as a reference checker. |
| [`docs-site/`](docs-site/README.md) | Static site-notes browser (generator ready; goes live with GitHub Pages once public). |
| [`translations/`](translations/README.md) | Structure for community translations (none yet; native review required). |
| [`readable-web/`](readable-web/README.md) | The page-to-card tool, with tests. |
| [`tools/`](tools/) | Validators, the schema check, the site-index generator, the benchmark and the demo recorder. |
| [`docs/`](docs/) | [FAQ](docs/FAQ.md). |
| [`CHANGELOG.md`](CHANGELOG.md) | What changed, and when. |
| [`llms.txt`](llms.txt) | Machine-readable index. |

## Honest limits

- The playbook is guidance, not a guarantee. Models still make mistakes. Keep a human in the loop for money, accounts and messages.
- Site notes are `seed` until verified. Each one records only an HTTP check from a cloud server on 2026-12-03, plus general knowledge. Websites change often. Treat every note as a lead and help by verifying one.
- `readable-web` does not solve CAPTCHAs, log in, or bypass paywalls. Without `--render` it does not run JavaScript; it says so when a page looks JavaScript-rendered, and `--render` (needs a local Chrome) covers simple cases only.
- Hidden-text removal covers inline styles, the `hidden` attribute, `aria-hidden`, and classes defined in the page's own `<style>` blocks. Text hidden from an external stylesheet still gets through. Treat all page text as untrusted.
- The link audit uses a small two-level-suffix list, not the public suffix list, so registrable-domain comparisons are a heuristic. A flag is a lead, not a verdict.
- The form reader reports what the markup says. A page can render a different form with JavaScript, and `payment_hint` is a keyword match, not a card detector.
- The injection test is a smoke test. Passing it does not prove an agent is safe.
- This repo does not help bypass bot protection, paywalls or terms of service, and never will.

## Community

- Found a problem with a site note or the tool? [Open an issue](https://github.com/DulalDas/webwise-ai/issues/new/choose).
- Want to add or verify a site? See [CONTRIBUTING.md](CONTRIBUTING.md). One verified note is a great first contribution.
- Security reports: see [SECURITY.md](SECURITY.md).
- Be kind: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

CI runs the unit tests (Python 3.9, 3.10 and 3.12), the eval tests, the page-card schema check, the site-note validator, the skill validator, the link check, and a check that `sites/index.json` is up to date.

## License

[MIT](LICENSE). Created by [Dulal Das](https://www.facebook.com/share/1CJkZsQtna/).
