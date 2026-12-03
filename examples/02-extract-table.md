# Example 2: extract a table

**Task:** "Get the table of fees from this page as JSON."

```
python readable-web/readable_web.py https://example.com/fees --tables-json
```

Output (shape):
```json
[
  {
    "caption": "Fees by class",
    "headers": ["Class", "Fee (USD)"],
    "rows": [["Economy", "20"], ["Business", "40"]]
  }
]
```

Checks before you answer:
- Does the caption or nearby heading give the unit and date?
- Is there a footnote under the table ("tax not included")? Read it.
- Is the table complete, or does the page say "showing 10 of 48"?
- Do the row counts match the page?

Report the table and the caveats. If numbers will be used for money, read the source cells again.
