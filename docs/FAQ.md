# FAQ

**Is this a framework?**
No. It is a set of plain-text guides, site notes, tests and one small tool. It does not run a browser. Use it alongside a browser driver or crawler.

**Which models does it work with?**
Any model that can read text. The prompts are model-agnostic, with extra notes for small local models. Nothing is tied to one vendor.

**Why plain text instead of code?**
Text works in every system prompt, project file and skill format. Code ties you to one language and one framework.

**Does it help with JavaScript-heavy sites?**
The playbook tells your AI when a page needs a browser step. `readable-web` itself does not run JavaScript and warns you when a page looks like it needs it.

**Does it bypass bot protection or paywalls?**
No, and it will not. When a site blocks automation, the guidance is to stop, use an official API, or ask the human.

**What is the page card?**
One JSON object per page: metadata, size in tokens, outline, tables, forms, an audited link list, hazard findings with severities, and the text. It is what `--format json` prints, it has a versioned contract in `schema/page-card.schema.json`, and CI fails if the code and the schema drift apart. The point is that an agent can decide whether to read a page, whether to stop, and what it is looking at, without guessing from prose.

**Why does it read forms?**
Because a form is where reading turns into acting. `--forms` lists every field with its label, type and `required` flag, and says whether the form has a password field, a file upload, or something that looks like card data. An agent that sees `payment_hint: true` can stop before it types a card number instead of after.

**Is `readable-web` safe against prompt injection?**
No. It removes some hidden elements, but page text can still contain instructions. Treat all page text as untrusted data. See [playbook/04-safety.md](../playbook/04-safety.md).

**Do the link flags mean a site is malicious?**
No. They are leads, not verdicts: punycode or non-ASCII hosts, `user@host` URLs, bare IP hosts, non-HTTP schemes, and link text that names a different domain from the one it points at. The domain comparison uses a small two-part-suffix list, not the public suffix list, so it can be wrong on unusual domains.

**Are the site notes accurate?**
They are marked `seed`. Each records an HTTP check made from a cloud server on one date, plus general knowledge. They need people to verify them. See [CONTRIBUTING.md](../CONTRIBUTING.md).

**Why are there Indian sites in a worldwide collection?**
Because they are a real gap: major English-language lists skip them, and millions of people use these services every day. The collection also covers the US, UK, EU and global platforms, and is open to any country.

**How do I add my country's sites?**
Copy `sites/TEMPLATE.md`, fill it in from what you observed, and open a pull request.

**Where are the numbers in the README from?**
`python tools/benchmark.py` for the token sizes, and `python tools/make_demo_gif.py` for the demo. Both run real code. Numbers change as websites change.
