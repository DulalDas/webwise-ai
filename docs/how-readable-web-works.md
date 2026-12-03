# How readable-web works

A short tour of `readable-web/readable_web.py` (about 570 lines, standard library only).

1. **Fetch.** `urllib` with an honest User-Agent, a timeout, a 5 MB cap and charset detection. Optional `--check-robots` reads `robots.txt` first with `urllib.robotparser`.
2. **Parse.** `html.parser` builds a small tree. Unclosed tags are tolerated.
3. **Pick the main content.** In order: a `<main>` with enough text, the largest `<article>`, or the block with the best score of text length times (1 minus link density).
4. **Drop boilerplate.** `<script>`, `<style>`, `<nav>`, `<footer>`, `<aside>`, `role="navigation"` and similar, plus elements whose class or id looks like a menu, cookie banner, sidebar, share bar or toolbar. Elements marked `hidden`, `aria-hidden="true"`, or with inline `display:none` or `visibility:hidden` are skipped.
5. **Render.** Headings, paragraphs, nested lists, code blocks, quotes, bold, italic, links (made absolute) and tables, including captions and column spans.
6. **Report.** Optional JSON with metadata, outline, tables, links and an approximate token count. Warnings on stderr for very short output, JavaScript-only pages and possible CAPTCHAs.

## Known weak spots

- No JavaScript. No external CSS, so styles from stylesheets are not seen.
- The main-content choice is a heuristic and can pick the wrong block on unusual pages. Use `--whole-page`.
- Layout tables, such as Wikipedia infoboxes, come out noisy.
- Image alt text and tiny text are kept, because they can carry real content. That also means they can carry injected instructions.

## Tests

`python -m unittest discover -s readable-web/tests` covers boilerplate removal, tables, links, outline, metadata, warnings and robots rules.
