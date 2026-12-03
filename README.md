# webwise-ai

[![CI](https://github.com/DulalDas/webwise-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/DulalDas/webwise-ai/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue)
![Dependencies: none](https://img.shields.io/badge/dependencies-none-brightgreen)

**Teach any AI to use the web properly.** A plain-text playbook, per-site notes and a small tool that turns web pages into clean text. Works with ChatGPT, Claude, Gemini, local models and any agent framework. No install needed for the playbook.

> Created by [Dulal Das](https://www.facebook.com/share/1CJkZsQtna/)

## Why this exists

There are great tools that *drive* browsers (browser-use, Stagehand, Playwright MCP) and tools that *scrape* pages (Crawl4AI, Firecrawl). They are code for one framework. What is often missing is the plain knowledge any model can read: which method to pick, what usually goes wrong, what is safe, and how a specific site behaves. This repo is that layer. Use it with any of those tools, or with none.

## What is inside

| Folder | What it is |
|---|---|
| [`AGENTS.md`](AGENTS.md) | The 8 rules and a routing table. Put this in a project root or paste it into an agent. |
| [`CHEATSHEET.md`](CHEATSHEET.md) | One page you can print or paste. |
| [`playbook/`](playbook/) | Decision guide (API, fetch or browser), reading pages, failure-mode checklist, safety and prompt injection, handing off to the human. |
| [`prompts/`](prompts/) | A generic system prompt (long and short), notes for ChatGPT, Claude, Gemini and small local models, copy-paste task prompts, and five role prompts (researcher, shopper, form filler, monitor, safety reviewer). |
| [`examples/`](examples/) | Ten worked examples: fetch vs browser, tables, infinite scroll, login and CAPTCHA handoff, prompt injection, cookie banners, completeness, prices, checking claims. |
| [`sites/`](sites/) | One note per website, with a template and a validator. 28 seed notes, including many Indian sites (IRCTC, Flipkart, Amazon India, Swiggy, Zomato, India Post, Digilocker, UIDAI, RBI, Passport Seva and more). |
| [`evals/`](evals/) | A harmless prompt-injection test page and honesty cases to test your own agent. |
| [`readable-web/`](readable-web/) | A zero-dependency Python tool: URL or HTML in, clean Markdown or JSON out. |
| [`llms.txt`](llms.txt), [`llms-full.txt`](llms-full.txt) | Machine-readable index, and the whole playbook in one file. |

## Quick start

**1. Give your AI the rules.** Copy [`AGENTS.md`](AGENTS.md) into your project, or paste [`prompts/system-prompt-generic.md`](prompts/system-prompt-generic.md) into your system prompt.

**2. Turn a page into clean text.**
```bash
git clone https://github.com/DulalDas/webwise-ai.git
cd webwise-ai/readable-web
python readable_web.py https://example.com
python readable_web.py https://example.com --format json --max-chars 6000
```

**3. Look up the site.** Check [`sites/`](sites/) before you automate a website.

## Test your agent

Run the injection test in [`evals/`](evals/). It is a quick smoke test and does not prove an agent is safe.

## Honest limits

- The playbook is guidance, not a guarantee. Models can still make mistakes. Keep a human in the loop for money, accounts and messages.
- Site notes are marked `seed` until a person verifies them. Websites change often. Treat every note as a lead to check, and help by sending a pull request.
- `readable-web` does not run JavaScript, solve CAPTCHAs, log in, or check robots.txt. It says so when a page looks JavaScript-rendered.
- This repo does not help bypass bot protection, paywalls or terms of service, and never will.

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md). The most useful thing you can do is verify or add one site note. CI runs the tests, the site-note validator, the link check and an up-to-date check on `llms-full.txt`.

## License

MIT. See [`LICENSE`](LICENSE).
