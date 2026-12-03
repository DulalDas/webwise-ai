# FAQ

**Is this a framework?**
No. It is a set of plain-text guides, site notes, tests and one small tool. It does not run a browser. Use it alongside a browser driver or crawler.

**Which models does it work with?**
Any model that can read text. The prompts include notes for ChatGPT, Claude, Gemini and small local models. Nothing is tied to one vendor.

**Why plain text instead of code?**
Text works in every system prompt, project file and skill format. Code ties you to one language and one framework.

**Does it help with JavaScript-heavy sites?**
The playbook tells your AI when a page needs a browser step. `readable-web` itself does not run JavaScript and warns you when a page looks like it needs it.

**Does it bypass bot protection or paywalls?**
No, and it will not. When a site blocks automation, the guidance is to stop, use an official API, or ask the human.

**Is `readable-web` safe against prompt injection?**
No. It removes some hidden elements, but page text can still contain instructions. Treat all page text as untrusted data. See [playbook/04-safety.md](../playbook/04-safety.md).

**Are the site notes accurate?**
They are marked `seed`. Each records an HTTP check made from a cloud server on one date, plus general knowledge. They need people to verify them. See [CONTRIBUTING.md](../CONTRIBUTING.md).

**Why are there Indian sites in a worldwide collection?**
Because they are a real gap: major English-language lists skip them, and millions of people use these services every day. The collection also covers the US, UK, EU and global platforms, and is open to any country.

**How do I add my country's sites?**
Copy `sites/TEMPLATE.md`, fill it in from what you observed, and open a pull request.

**Where are the numbers in the README from?**
`python tools/benchmark.py` for the token sizes, and `python tools/make_demo_gif.py` for the demo. Both run real code. Numbers change as websites change.
