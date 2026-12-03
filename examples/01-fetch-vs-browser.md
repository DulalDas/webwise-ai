# Example 1: fetch or browser?

**Task:** "What is the current population of Kolkata according to Wikipedia?"

1. Step 1, API: Wikipedia has a REST API.
   `curl -s "https://en.wikipedia.org/api/rest_v1/page/summary/Kolkata"` returns JSON with a short extract.
2. The summary has no population number, so go to step 2, fetch the article:
   `curl -s "https://en.wikipedia.org/w/index.php?title=Kolkata&action=raw"` returns the wikitext.
3. Search for "population" in the output and read the infobox line and the Demographics section. Ignore the cited number if the year is old.
4. Answer with: value, year, article URL, the date you read it.

**Why not a browser?** The page is server-rendered. A browser would add seconds and thousands of tokens for no gain.

**Contrast:** A flight-search results page is rendered by JavaScript after a search. Raw fetch returns an empty shell. Go to step 4 or 5.
