# Gemini

Where to put it: a Gem's instructions, `system_instruction` in the API, or the start of the chat.

## What to know
- Gemini can read URLs you give it and handle long pages, PDFs and images. Still ask it to quote its sources.
- For long documents, ask for a section-by-section extraction before the final answer.
- If URL reading is off or fails, it may answer from memory. Ask it to state whether it actually opened the page.

## Prompt
Start with the [generic prompt](system-prompt-generic.md), then add:

```
At the start of your answer, state for each URL whether you opened it successfully. If you could not, say so and do not answer from memory.
```
