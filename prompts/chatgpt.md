# ChatGPT / OpenAI models

Where to put it: Custom Instructions, a Project's instructions, a Custom GPT's instructions, or the `developer` message in the API.

## What to know
- With browsing on, ChatGPT can open pages itself. Give it the URL and say what to look for. It may summarise from a snippet, so ask it to quote the exact passage.
- Pages that need JavaScript, logins or clicks may not load in plain browsing. Say so in the task, or use an agent mode that controls a browser.
- Ask for citations as URLs, not just site names.

## Prompt
Start with the [generic prompt](system-prompt-generic.md), then add:

```
When you browse, quote the exact sentence or table row that supports each claim, with its URL. If a page did not load fully, say so before answering.
```

## Task template
```
Open <URL>. Find <thing>. Reply with: the value, the exact quote, the URL, and today's date as read. If the page asks for a login or CAPTCHA, stop and tell me.
```
