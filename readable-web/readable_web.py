#!/usr/bin/env python3
"""readable-web: turn a web page into clean, AI-readable text.

Python 3.8+, standard library only.
Created by Dulal Das. License: MIT.

Usage:
    python readable_web.py URL_OR_FILE [--format md|text|json] [--tables-json]
                           [--links] [--outline] [--max-chars N] [--no-fetch-warn]
    cat page.html | python readable_web.py - --format md
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from html.parser import HTMLParser

__version__ = "1.0.0"
USER_AGENT = "readable-web/1.0 (+https://github.com/DulalDas/webwise-ai)"

SKIP_TAGS = {"script", "style", "noscript", "template", "svg", "canvas", "iframe",
             "object", "embed", "head", "form_hidden"}
BOILER_TAGS = {"nav", "footer", "aside", "header"}
BOILER_HINT = re.compile(
    r"(^|[-_ ])(nav|navbar|menu|footer|sidebar|cookie|consent|banner|advert|ads?|promo|"
    r"popup|modal|newsletter|share|social|breadcrumb|related|comments?|toolbar|tools|tabs|toc|pinnable|jump|skip|indicators|dropdown|printfooter|catlinks|sitesub|menus?|sidebar)([-_ ]|$)", re.I)
BLOCK_TAGS = {"p", "div", "section", "article", "main", "ul", "ol", "li", "table", "tr",
              "h1", "h2", "h3", "h4", "h5", "h6", "pre", "blockquote", "br", "hr",
              "figure", "figcaption", "details", "summary", "dl", "dt", "dd"}
VOID = {"br", "hr", "img", "input", "meta", "link", "area", "base", "col", "embed",
        "param", "source", "track", "wbr"}


class Node:
    __slots__ = ("tag", "attrs", "children", "parent", "text")

    def __init__(self, tag, attrs=None, parent=None, text=None):
        self.tag = tag
        self.attrs = dict(attrs or [])
        self.children = []
        self.parent = parent
        self.text = text


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root")
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.cur)
        self.cur.children.append(node)
        if tag not in VOID:
            self.cur = node

    def handle_startendtag(self, tag, attrs):
        self.cur.children.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not self.root:
            if n.tag == tag:
                self.cur = n.parent
                return
            n = n.parent

    def handle_data(self, data):
        if data:
            self.cur.children.append(Node("#text", parent=self.cur, text=data))


def parse_html(html):
    tb = TreeBuilder()
    tb.feed(html)
    tb.close()
    return tb.root


def find_all(node, tag):
    out = []
    for c in node.children:
        if c.tag == tag:
            out.append(c)
        out.extend(find_all(c, tag))
    return out


def find_first(node, tag):
    for c in node.children:
        if c.tag == tag:
            return c
        r = find_first(c, tag)
        if r:
            return r
    return None


def text_of(node):
    if node.tag == "#text":
        return node.text
    if node.tag in SKIP_TAGS:
        return ""
    return "".join(text_of(c) for c in node.children)


def clean_ws(s):
    return re.sub(r"\s+", " ", s).strip()


def is_hidden(node):
    a = node.attrs
    if "hidden" in a or a.get("aria-hidden") == "true":
        return True
    style = (a.get("style") or "").replace(" ", "").lower()
    return "display:none" in style or "visibility:hidden" in style


def is_boiler(node):
    if node.tag in BOILER_TAGS:
        # a header inside <article>/<main> is usually the article heading: keep it
        p = node.parent
        while p is not None:
            if p.tag in ("article", "main"):
                return False
            p = p.parent
        return True
    role = (node.attrs.get("role") or "").lower()
    if role in ("navigation", "banner", "contentinfo", "complementary", "search"):
        return True
    ident = " ".join([node.attrs.get("class", ""), node.attrs.get("id", "")])
    return bool(ident.strip() and BOILER_HINT.search(ident))


def link_density(node):
    total = len(clean_ws(text_of(node)))
    if total == 0:
        return 1.0
    links = sum(len(clean_ws(text_of(a))) for a in find_all(node, "a"))
    return links / total


def pick_main(root):
    """Choose the content root: <main>, <article>, or the best-scoring block."""
    for tag in ("main",):
        n = find_first(root, tag)
        if n and len(clean_ws(text_of(n))) > 200:
            return n
    arts = find_all(root, "article")
    if arts:
        best = max(arts, key=lambda n: len(clean_ws(text_of(n))))
        if len(clean_ws(text_of(best))) > 200:
            return best
    body = find_first(root, "body") or root
    best, best_score = body, -1.0

    def walk(n):
        nonlocal best, best_score
        for c in n.children:
            if c.tag in ("div", "section", "td") and not is_boiler(c) and not is_hidden(c):
                t = len(clean_ws(text_of(c)))
                if t > 200:
                    score = t * (1 - link_density(c))
                    # prefer the smallest block that still holds most text
                    if score > best_score * 1.05:
                        best, best_score = c, score
                walk(c)
    walk(body)
    return best


class MDRenderer:
    def __init__(self, base_url=None, keep_links=True, keep_images=False):
        self.base = base_url
        self.keep_links = keep_links
        self.keep_images = keep_images
        self.out = []
        self.links = []
        self.tables = []
        self.outline = []

    # --- helpers ---
    def abs(self, href):
        if not href:
            return ""
        href = href.strip()
        if href.startswith(("javascript:", "mailto:", "tel:", "data:", "#")):
            return ""
        return urllib.parse.urljoin(self.base, href) if self.base else href

    def inline(self, node):
        if node.tag == "#text":
            return re.sub(r"\s+", " ", node.text)
        if node.tag in SKIP_TAGS or is_hidden(node) or node.tag in ("form_hidden",):
            return ""
        if node.tag == "br":
            return "\n"
        if node.tag == "img":
            alt = clean_ws(node.attrs.get("alt", ""))
            if self.keep_images and alt:
                return "![%s](%s)" % (alt, self.abs(node.attrs.get("src", "")))
            return alt
        inner = "".join(self.inline(c) for c in node.children)
        if node.tag in ("b", "strong") and inner.strip():
            return "**%s**" % inner.strip()
        if node.tag in ("i", "em") and inner.strip():
            return "*%s*" % inner.strip()
        if node.tag == "code" and inner.strip():
            return "`%s`" % inner.strip()
        if node.tag == "a":
            href = self.abs(node.attrs.get("href", ""))
            label = clean_ws(inner)
            if href and label:
                self.links.append({"text": label, "url": href})
                if self.keep_links:
                    return "[%s](%s)" % (label, href)
            return inner
        return inner

    def emit(self, s):
        s = s.rstrip()
        if s:
            self.out.append(s)

    # --- block rendering ---
    def block(self, node, depth=0):
        tag = node.tag
        if tag == "#text":
            t = clean_ws(node.text)
            if t:
                self.emit(t)
            return
        if tag in SKIP_TAGS or is_hidden(node) or is_boiler(node):
            return
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            lvl = int(tag[1])
            t = clean_ws(self.inline(node))
            if t:
                self.outline.append({"level": lvl, "text": re.sub(r"[*`]|\]\([^)]*\)|\[", "", t)})
                self.emit("%s %s" % ("#" * lvl, t))
            return
        if tag == "p":
            t = clean_ws(self.inline(node))
            if t:
                self.emit(t)
            return
        if tag == "pre":
            code = text_of(node).strip("\n")
            if code.strip():
                self.emit("```\n%s\n```" % code)
            return
        if tag == "blockquote":
            sub = MDRenderer(self.base, self.keep_links, self.keep_images)
            for c in node.children:
                sub.block(c)
            self.links.extend(sub.links)
            txt = "\n\n".join(sub.out)
            if txt:
                self.emit("\n".join("> " + l for l in txt.split("\n")))
            return
        if tag in ("ul", "ol"):
            self.list_block(node, depth)
            return
        if tag == "table":
            self.table_block(node)
            return
        if tag == "hr":
            self.emit("---")
            return
        if tag in ("dl",):
            for c in node.children:
                if c.tag == "dt":
                    self.emit("**%s**" % clean_ws(self.inline(c)))
                elif c.tag == "dd":
                    self.emit(": " + clean_ws(self.inline(c)))
            return
        if tag == "img":
            t = self.inline(node)
            if t.strip():
                self.emit(t)
            return
        # container: render children; collect stray inline runs as paragraphs
        run = []

        def flush():
            t = clean_ws("".join(run))
            run.clear()
            if t:
                self.emit(t)
        for c in node.children:
            if c.tag == "#text" or (c.tag not in BLOCK_TAGS and c.tag not in SKIP_TAGS
                                    and not is_boiler(c)):
                run.append(self.inline(c))
            else:
                flush()
                self.block(c, depth)
        flush()

    def list_block(self, node, depth):
        lines = []
        idx = 0
        for li in node.children:
            if li.tag != "li" or is_hidden(li):
                continue
            idx += 1
            marker = ("%d." % idx) if node.tag == "ol" else "-"
            parts, nested = [], []
            for c in li.children:
                if c.tag in ("ul", "ol"):
                    sub = MDRenderer(self.base, self.keep_links, self.keep_images)
                    sub.list_block(c, depth + 1)
                    self.links.extend(sub.links)
                    nested.extend(sub.out)
                elif c.tag in BLOCK_TAGS and c.tag not in ("br",):
                    sub = MDRenderer(self.base, self.keep_links, self.keep_images)
                    sub.block(c)
                    self.links.extend(sub.links)
                    parts.append(" ".join(sub.out))
                else:
                    parts.append(self.inline(c))
            text = clean_ws(" ".join(parts))
            if text or nested:
                lines.append("%s%s %s" % ("  " * depth, marker, text))
                for n in nested:
                    lines.extend(n.split("\n"))
        if lines:
            self.out.append("\n".join(lines))

    def table_block(self, node):
        caption = ""
        cap = find_first(node, "caption")
        if cap:
            caption = clean_ws(text_of(cap))
        rows = []
        header_flags = []
        for tr in find_all(node, "tr"):
            cells, hdr = [], False
            for c in tr.children:
                if c.tag in ("td", "th"):
                    t = clean_ws(self.inline(c)).replace("|", "\\|")
                    try:
                        span = max(1, min(int(c.attrs.get("colspan", 1)), 20))
                    except ValueError:
                        span = 1
                    cells.extend([t] + [""] * (span - 1))
                    if c.tag == "th":
                        hdr = True
            if cells:
                rows.append(cells)
                header_flags.append(hdr)
        if not rows:
            return
        width = max(len(r) for r in rows)
        rows = [r + [""] * (width - len(r)) for r in rows]
        if header_flags[0]:
            headers, body = rows[0], rows[1:]
        else:
            headers, body = ["Col %d" % (i + 1) for i in range(width)], rows
        self.tables.append({"caption": caption, "headers": [plain(h) for h in headers],
                            "rows": [[plain(c) for c in r] for r in body]})
        md = []
        if caption:
            md.append("**%s**\n" % caption)
        md.append("| " + " | ".join(headers) + " |")
        md.append("|" + "|".join(["---"] * width) + "|")
        for r in body:
            md.append("| " + " | ".join(r) + " |")
        self.emit("\n".join(md))


def get_meta(root):
    meta = {"title": "", "description": "", "lang": "", "canonical": "", "published": ""}
    html = find_first(root, "html")
    if html:
        meta["lang"] = html.attrs.get("lang", "")
    t = find_first(root, "title")
    if t:
        meta["title"] = clean_ws(text_of(t))
    for m in find_all(root, "meta"):
        name = (m.attrs.get("name") or m.attrs.get("property") or "").lower()
        content = m.attrs.get("content", "")
        if name in ("description", "og:description") and not meta["description"]:
            meta["description"] = clean_ws(content)
        if name in ("og:title",) and not meta["title"]:
            meta["title"] = clean_ws(content)
        if name in ("article:published_time", "date", "pubdate") and not meta["published"]:
            meta["published"] = content
    for l in find_all(root, "link"):
        if (l.attrs.get("rel") or "").lower() == "canonical":
            meta["canonical"] = l.attrs.get("href", "")
    return meta


def estimate_tokens(s):
    """Rough estimate: about 4 characters per token for English text."""
    return max(1, len(s) // 4)


def extract(html, url=None, keep_links=True, keep_images=False, whole_page=False):
    root = parse_html(html)
    meta = get_meta(root)
    if url and not meta["canonical"]:
        meta["canonical"] = url
    main = (find_first(root, "body") or root) if whole_page else pick_main(root)
    r = MDRenderer(url, keep_links, keep_images)
    for c in main.children:
        r.block(c)
    # pick_main may return an element whose own heading is a sibling; add the page h1 if missing
    md = "\n\n".join(r.out)
    md = re.sub(r"\n{3,}", "\n\n", md).strip()
    if meta["title"] and not re.match(r"#\s", md):
        md = "# %s\n\n%s" % (meta["title"], md)
    seen, links = set(), []
    for l in r.links:
        if l["url"] not in seen:
            seen.add(l["url"])
            links.append(l)
    return {"meta": meta, "markdown": md, "outline": r.outline, "tables": r.tables,
            "links": links}


def plain(md):
    s = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", md)
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"[*`]{1,2}", "", s)
    s = re.sub(r"^#{1,6}\s*", "", s, flags=re.M)
    return s


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={
        "User-Agent": USER_AGENT,
        "Accept": "text/html,application/xhtml+xml;q=0.9,*/*;q=0.5",
        "Accept-Language": "en;q=0.9"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read(5_000_000)
        ctype = resp.headers.get("Content-Type", "")
        m = re.search(r"charset=([\w-]+)", ctype, re.I)
        enc = m.group(1) if m else None
        if not enc:
            m2 = re.search(rb"<meta[^>]+charset=[\"']?([\w-]+)", raw[:4096], re.I)
            enc = m2.group(1).decode("ascii") if m2 else "utf-8"
        try:
            text = raw.decode(enc, errors="replace")
        except LookupError:
            text = raw.decode("utf-8", errors="replace")
        return text, resp.geturl(), resp.status, ctype


def robots_allows(url, user_agent=USER_AGENT, rules_text=None, timeout=10):
    """Return True/False if robots.txt allows fetching url, or None if it cannot be read.

    Pass rules_text to test offline. A missing robots.txt (404) means allowed.
    """
    rp = urllib.robotparser.RobotFileParser()
    if rules_text is not None:
        rp.parse(rules_text.splitlines())
    else:
        parts = urllib.parse.urlsplit(url)
        robots_url = "%s://%s/robots.txt" % (parts.scheme, parts.netloc)
        try:
            req = urllib.request.Request(robots_url, headers={"User-Agent": user_agent})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                rp.parse(resp.read(500_000).decode("utf-8", errors="replace").splitlines())
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                return True
            if e.code in (401, 403):
                return False
            return None
        except (urllib.error.URLError, OSError):
            return None
    return rp.can_fetch(user_agent, url)


def warnings_for(html, result):
    w = []
    words = len(result["markdown"].split())
    if words < 40:
        low = html.lower()
        if "enable javascript" in low or "<noscript" in low or 'id="root"' in low or \
                'id="__next"' in low or 'id="app"' in low:
            w.append("Very little text and the page looks JavaScript-rendered. "
                     "Use a browser step (see playbook/01-decision-guide.md).")
        else:
            w.append("Very little text found. The page may be blocked, empty or login-gated.")
    low = html.lower()
    if words < 150 and re.search(r"captcha|are you a robot|verify you are human", low):
        w.append("Possible CAPTCHA or bot check on this page. Hand off to the human.")
    return w


def main(argv=None):
    ap = argparse.ArgumentParser(description="Turn a web page into clean, AI-readable text.")
    ap.add_argument("source", help="URL, HTML file path, or - for stdin")
    ap.add_argument("--format", choices=["md", "text", "json"], default="md")
    ap.add_argument("--tables-json", action="store_true", help="print only the tables as JSON")
    ap.add_argument("--links", action="store_true", help="print only the links as JSON")
    ap.add_argument("--outline", action="store_true", help="print only the heading outline")
    ap.add_argument("--no-links", action="store_true", help="drop link URLs from the text")
    ap.add_argument("--images", action="store_true", help="keep image alt text and URLs")
    ap.add_argument("--whole-page", action="store_true", help="skip main-content detection")
    ap.add_argument("--max-chars", type=int, default=0, help="truncate output to N characters")
    ap.add_argument("--check-robots", action="store_true",
                    help="refuse to fetch a URL that robots.txt disallows for this tool")
    ap.add_argument("--timeout", type=int, default=20)
    ap.add_argument("--version", action="version", version=__version__)
    a = ap.parse_args(argv)

    url = None
    status = None
    try:
        if a.source == "-":
            html = sys.stdin.read()
        elif re.match(r"https?://", a.source, re.I):
            if a.check_robots:
                ok = robots_allows(a.source)
                if ok is False:
                    sys.stderr.write("robots.txt disallows this URL for this tool. Not fetched.\n")
                    return 3
                if ok is None:
                    sys.stderr.write("warning: could not read robots.txt; continuing.\n")
            html, url, status, _ = fetch(a.source, a.timeout)
        else:
            with open(a.source, encoding="utf-8", errors="replace") as f:
                html = f.read()
    except urllib.error.HTTPError as e:
        sys.stderr.write("HTTP %s from %s\n" % (e.code, a.source))
        if e.code in (401, 403):
            sys.stderr.write("Blocked or login needed. Do not work around it; ask the user.\n")
        if e.code == 429:
            sys.stderr.write("Rate limited. Slow down and honour Retry-After.\n")
        return 2
    except (urllib.error.URLError, OSError) as e:
        sys.stderr.write("Could not read %s: %s\n" % (a.source, e))
        return 2

    res = extract(html, url, keep_links=not a.no_links, keep_images=a.images,
                  whole_page=a.whole_page)
    for w in warnings_for(html, res):
        sys.stderr.write("warning: " + w + "\n")

    if a.tables_json:
        out = json.dumps(res["tables"], ensure_ascii=False, indent=2)
    elif a.links:
        out = json.dumps(res["links"], ensure_ascii=False, indent=2)
    elif a.outline:
        out = "\n".join("%s%s" % ("  " * (h["level"] - 1), h["text"]) for h in res["outline"])
    else:
        md = res["markdown"]
        if a.max_chars and len(md) > a.max_chars:
            md = md[:a.max_chars].rstrip() + "\n\n[truncated at %d characters]" % a.max_chars
        if a.format == "json":
            out = json.dumps({
                "url": url or a.source, "http_status": status, "meta": res["meta"],
                "outline": res["outline"], "tables": res["tables"], "links": res["links"],
                "markdown": md, "approx_tokens": estimate_tokens(md)},
                ensure_ascii=False, indent=2)
        elif a.format == "text":
            out = plain(md)
        else:
            out = md
    sys.stdout.write(out + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
