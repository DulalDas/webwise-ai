# Example 3: infinite scroll

**Task:** "List all products on this category page."

1. Read the page. Note any count shown ("212 items").
2. Count items currently in the DOM (for example by counting product cards).
3. Scroll to the bottom. Wait 1 to 2 seconds for new items.
4. Count again. If the count grew, go to step 3.
5. Stop when the count has not changed for 2 rounds, or when it equals the claimed total, or when you hit your limit (say 300 items).
6. Remove duplicates by product URL.
7. Report: collected N of the claimed M, and whether you stopped at your limit.

Also check first: many sites expose the same list as `?page=2`, a sitemap or an API. That is faster and more complete than scrolling.
