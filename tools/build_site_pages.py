#!/usr/bin/env python3
"""Build a static HTML browser of the site notes into docs-site/build/.

Small, dependency-free Markdown-to-HTML for the constructs the site notes use
(headings, tables, lists, paragraphs, inline code, bold, links). The output is
a static site that GitHub Pages can serve once the repository is public.

Usage:
    python tools/build_site_pages.py            # write docs-site/build/
"""
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SDIR = os.path.join(ROOT, "sites")
OUT = os.path.join(ROOT, "docs-site", "build")

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} - webwise-ai site notes</title>
<style>
body {{ max-width: 46em; margin: 2em auto; padding: 0 1em;
  font-family: system-ui, sans-serif; line-height: 1.5; }}
table {{ border-collapse: collapse; }}
td, th {{ border: 1px solid #ccc; padding: .3em .6em; }}
code {{ background: #f4f4f4; padding: 0 .2em; }}
</style></head><body>
{body}
<hr><p><small>Generated from the webwise-ai site notes. Created by Dulal Das.</small></p>
</body></html>
"""


def inline(text):
    text = html.escape(text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\[([^]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    return text


def md_to_html(md):
    """HTML for the Markdown subset used in the site notes."""
    out, i, lines = [], 0, md.splitlines()
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.strip() == "---":
            i += 1
            continue
        m = re.match(r"(#{1,6})\s+(.*)", line)
        if m:
            lvl = len(m.group(1))
            out.append("<h%d>%s</h%d>" % (lvl, inline(m.group(2)), lvl))
            i += 1
            continue
        if line.lstrip().startswith("|"):
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            out.append("<table>")
            for r, cells in enumerate(rows):
                tag = "th" if r == 0 else "td"
                out.append("<tr>" + "".join("<%s>%s</%s>" % (tag, inline(c), tag)
                                            for c in cells) + "</tr>")
            out.append("</table>")
            continue
        m = re.match(r"\s*[-*]\s+(.*)", line)
        if m:
            out.append("<ul>")
            while i < len(lines):
                m = re.match(r"\s*[-*]\s+(.*)", lines[i])
                if not m:
                    break
                out.append("<li>%s</li>" % inline(m.group(1)))
                i += 1
            out.append("</ul>")
            continue
        out.append("<p>%s</p>" % inline(line))
        i += 1
    return "\n".join(out)


def strip_frontmatter(text):
    return re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)


def build():
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(SDIR, "index.json"), encoding="utf-8") as f:
        index = json.load(f)
    rows = []
    for domain, meta in sorted(index["notes"].items()):
        with open(os.path.join(SDIR, domain + ".md"), encoding="utf-8") as f:
            body = md_to_html(strip_frontmatter(f.read()))
        with open(os.path.join(OUT, domain + ".html"), "w", encoding="utf-8") as f:
            f.write(PAGE.format(title=meta["name"], body=body))
        rows.append('<tr><td><a href="%s.html">%s</a></td><td>%s</td>'
                    "<td>%s</td><td>%s</td></tr>"
                    % (domain, html.escape(meta["name"]), domain,
                       meta["category"], meta["status"]))
    listing = ("<h1>webwise-ai site notes</h1>\n"
               "<p>How an AI should read each of these sites: what works, what "
               "breaks, and what the human must do. Every note is "
               "<code>seed</code> until a person verifies it.</p>\n"
               "<table><tr><th>Site</th><th>Domain</th><th>Category</th>"
               "<th>Status</th></tr>%s</table>" % "\n".join(rows))
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(PAGE.format(title="Index", body=listing))
    return len(rows)


if __name__ == "__main__":
    n = build()
    print("wrote %s (%d notes + index)" % (OUT, n))
    sys.exit(0)
