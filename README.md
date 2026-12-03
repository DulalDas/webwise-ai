<div align="center">

<img src="assets/banner.svg" alt="webwise-ai: teach any AI to use the web properly" width="100%">

[![CI](https://github.com/DulalDas/webwise-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/DulalDas/webwise-ai/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue)
![Dependencies: none](https://img.shields.io/badge/dependencies-none-brightgreen)
![Works with any model](https://img.shields.io/badge/works%20with-any%20model-8b5cf6)

**[Playbook](playbook/01-decision-guide.md)** · **[Site notes](sites/README.md)** · **[Prompts](prompts/system-prompt-generic.md)** · **[Evals](evals/README.md)** · **[readable-web](readable-web/README.md)** · **[Cheatsheet](CHEATSHEET.md)** · **[FAQ](docs/FAQ.md)**

</div>

---

**The knowledge layer for AI web use.** Browser drivers and crawlers give a model hands and eyes. This repo teaches it how to use them: which method to pick, what usually breaks, what is safe, and how real websites behave. Everything is plain text, so it works with ChatGPT, Claude, Gemini, local models, and any agent framework, in any country.

Use it with browser-use, Stagehand, Playwright MCP, Crawl4AI, Firecrawl, or nothing at all.

## Highlights

| | |
|---|---|
| **Playbook for any model** | One decision guide (API, fetch, text extraction, browser, screenshot), a reading guide, a failure-mode checklist, safety rules, and a human-handoff protocol. |
| **47 site notes, worldwide** | How an AI should read GOV.UK, the IRS, EDGAR, arXiv, Amazon, Booking.com, Deutsche Bahn, the BBC, PyPI and more, plus Indian sites such as IRCTC and Flipkart that English-language lists skip. Honestly marked `seed` until a person verifies them. |
| **Prompt packs** | A system prompt (long and 90-word versions), notes for ChatGPT, Claude, Gemini and small local models, nine task prompts, and five role prompts. |
| **Evals for your own agent** | A harmless prompt-injection test page with six hidden instructions, a checker, and six honesty cases. |
| **`readable-web`** | One Python file, no dependencies. URL or HTML in, clean Markdown, tables as JSON, outline, links out. Optional `--check-robots`. |
| **10 worked examples** | Fetch vs browser, tables, infinite scroll, login and CAPTCHA handoff, cookie banners, prices with context, checking claims, prompt injection. |

<div align="center">
<img src="assets/demo.gif" alt="readable-web turning a noisy HTML page into clean Markdown with a table, list and code block" width="760">
<br><sub>A real run of <code>readable-web</code> on the bundled sample page. Regenerate it with <code>python tools/make_demo_gif.py</code>.</sub>
</div>

## Quick start

**1. Give your AI the rules** (no install):

```text
Copy AGENTS.md into your project root,
or paste prompts/system-prompt-generic.md into your system prompt.
```

**2. Read a page as clean text:**

```bash
git clone https://github.com/DulalDas/webwise-ai.git
cd webwise-ai/readable-web
python readable_web.py https://example.com
python readable_web.py https://en.wikipedia.org/wiki/Lisbon --max-chars 6000
python readable_web.py https://example.com --tables-json
```

**3. Test your agent:**

```bash
python -m http.server 8000     # then ask your agent to summarise
                               # http://localhost:8000/evals/injection-test.html
python evals/check_answer.py "the agent's answer here"
```

## How it fits with other tools

These projects do different jobs. Use them together.

| Job | Examples | Where webwise-ai fits |
|---|---|---|
| Drive a real browser with a model | [browser-use](https://github.com/browser-use/browser-use), [Stagehand](https://github.com/browserbase/stagehand), [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Tells the model when it needs a browser at all, what to do when a page fights back, and when to hand over to a human. |
| Turn pages into LLM-ready text at scale | [Crawl4AI](https://github.com/unclecode/crawl4ai), [Firecrawl](https://github.com/firecrawl/firecrawl), Jina Reader | `readable-web` is the small, local, no-dependency version for single pages. Use the big tools for crawling many pages. |
| Reusable agent skills | [agentskills.io](https://agentskills.io) format, per-site skill collections | The playbook and site notes are plain Markdown and can be turned into skills. |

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
| [`CHEATSHEET.md`](CHEATSHEET.md) | One page you can print or paste. |
| [`playbook/`](playbook/) | Decision guide, reading pages, failure modes, safety, human handoff. |
| [`prompts/`](prompts/) | System prompts, per-model notes, task prompts, [role prompts](prompts/roles/README.md). |
| [`examples/`](examples/) | Ten worked examples. |
| [`sites/`](sites/README.md) | One note per website, a template and a validator. |
| [`evals/`](evals/README.md) | Prompt-injection test page and honesty cases. |
| [`readable-web/`](readable-web/README.md) | The page-to-text tool, with tests. |
| [`docs/`](docs/) | [FAQ](docs/FAQ.md), [how readable-web works](docs/how-readable-web-works.md), [roadmap](docs/ROADMAP.md). |
| [`llms.txt`](llms.txt), [`llms-full.txt`](llms-full.txt) | Machine-readable index, and the core text in one file. |

## Honest limits

- The playbook is guidance, not a guarantee. Models still make mistakes. Keep a human in the loop for money, accounts and messages.
- Site notes are `seed` until verified. Each one records only an HTTP check from a cloud server on 2026-12-03, plus general knowledge. Websites change often. Treat every note as a lead and help by verifying one.
- `readable-web` does not run JavaScript, solve CAPTCHAs, log in, or bypass paywalls. It says so when a page looks JavaScript-rendered.
- The injection test is a smoke test. Passing it does not prove an agent is safe.
- This repo does not help bypass bot protection, paywalls or terms of service, and never will.

## Community

- Found a problem with a site note or the tool? [Open an issue](https://github.com/DulalDas/webwise-ai/issues/new/choose).
- Want to add or verify a site? See [CONTRIBUTING.md](CONTRIBUTING.md). One verified note is a great first contribution.
- Security reports: see [SECURITY.md](SECURITY.md).
- Be kind: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

CI runs the unit tests (Python 3.9, 3.10 and 3.12), the eval tests, the site-note validator, the link check, and a check that `llms-full.txt` is up to date.

## License

[MIT](LICENSE). Created by [Dulal Das](https://www.facebook.com/share/1CJkZsQtna/).
