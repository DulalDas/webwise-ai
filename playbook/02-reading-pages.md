# Reading pages well

## Order of attention
1. Title, URL, publish or update date.
2. Headings (the outline tells you where the answer lives).
3. The section you need, in full. Do not answer from a snippet.
4. Footnotes, "last updated", "terms apply", "excluding" and other small print.

## Tables
- Keep rows and columns. Convert to Markdown or JSON, not a flat paragraph.
- Read the header row and any merged header cells. State the unit (USD, EUR, %, kg) with each number.
- Check for "page 1 of N". A table that continues on the next page is not the whole table.
- If a number looks odd, re-read the exact cell before reporting it.

## Lists and pagination
- Look for "Next", page numbers, "Load more", or `?page=`. Note the total count if shown ("124 results") and check that you collected that many.
- Infinite scroll: scroll, wait for new items, repeat until the item count stops growing for 2 rounds. Stop at a sensible limit and say so.

## Prices, dates, availability
- Record currency, tax or no tax, per-unit or total, and the time you read it.
- Dates: write them unambiguously (`2026-12-03`). Note the time zone. Never guess a weekday; compute it.
- "In stock", "Only 2 left" and delivery estimates depend on location (postcode or ZIP code, country). Say which location the page assumed.

## Forms
- Read every label and any helper text before typing.
- Required fields are often marked only with `*` or a red outline.
- After submitting, read the confirmation page. A form that reloads with no message usually failed.

## PDFs and documents
- Extract text with a PDF tool. If the text comes out empty, the PDF is scanned: use OCR or vision.
- Quote page numbers.

## Images, charts, canvas
- Read alt text and captions first. Use vision only for what text cannot give you. Say that a chart value is an estimate when you read it from pixels.

## Language and encoding
- Check the `lang` attribute and the declared charset. For pages in other languages and scripts (Arabic, Japanese, Hindi, Spanish and others) keep the original script in quotes and translate separately.

## Long pages
- Work section by section. Keep a running list of facts with their section headings. Do not summarise a page you only half read.

## What to report
For each fact: the value, where it came from (URL + heading), when you read it, and your confidence. Mark anything you inferred.
