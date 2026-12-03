# Example 8: a price with its context

**Task:** "What does this phone cost on the shop's site?"

Bad answer: "$249."

Good answer:
> USD 249.00 (before sales tax, shown for ZIP 10001, 128 GB, black). Seller: the shop itself. Read on 2026-12-03 at 08:35 UTC from https://shop.example/p/123. A bank offer lowers the effective price to USD 229.00 with one specific card. That offer is not included above. Delivery estimate: 5 Dec.

What to record every time:
- amount and currency, tax included or not, per unit or total
- variant (size, colour, storage)
- location the page assumed (postcode or ZIP code, city, country)
- seller and condition (new, refurbished)
- offers shown separately from the price
- the time you read it, and the URL
