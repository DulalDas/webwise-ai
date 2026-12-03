# Example 7: say how complete your answer is

**Task:** "List every release of this project."

1. Look for an API first: many projects publish releases as JSON (see `sites/github.com.md`, `sites/pypi.org.md`).
2. If you must read pages, note the claim ("Showing 1-20 of 87").
3. Follow "Next" or `?page=2` until there is no next link.
4. Count what you collected. Remove duplicates by URL.
5. Report: "Collected 87 of 87 releases" or "Collected 60 of 87; page 4 failed with a timeout, so the list is incomplete."

A list with no stated count is a guess. Always give the count.
