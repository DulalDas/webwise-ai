#!/usr/bin/env python3
"""Generate sites/index.json from the frontmatter of the site notes.

Usage:
    python tools/build_site_index.py           # write sites/index.json
    python tools/build_site_index.py --check   # exit 1 if index.json is stale
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SDIR = os.path.join(ROOT, "sites")
INDEX = os.path.join(SDIR, "index.json")

KEYS = ("site", "name", "category", "country", "status", "last_verified",
        "needs_login", "has_api")


def parse_frontmatter(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise ValueError("%s has no frontmatter" % path)
    d = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        d[k.strip()] = v.strip()
    return d


def build():
    notes = {}
    for fn in sorted(os.listdir(SDIR)):
        if not fn.endswith(".md") or fn in ("README.md", "TEMPLATE.md"):
            continue
        fm = parse_frontmatter(os.path.join(SDIR, fn))
        domain = fn[:-3]
        if fm.get("site") and fm["site"] != domain:
            raise ValueError("%s: frontmatter site %r does not match the file name"
                             % (fn, fm["site"]))
        notes[domain] = {k: fm.get(k, "") for k in KEYS if k != "site"}
        notes[domain]["path"] = "sites/" + fn
    return {"count": len(notes), "notes": notes}


def main(argv):
    data = build()
    out = json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    if "--check" in argv:
        try:
            with open(INDEX, encoding="utf-8") as f:
                current = f.read()
        except OSError:
            current = ""
        if current != out:
            sys.stderr.write("sites/index.json is stale. Run: python tools/build_site_index.py\n")
            return 1
        return 0
    with open(INDEX, "w", encoding="utf-8") as f:
        f.write(out)
    print("wrote %s (%d notes)" % (INDEX, data["count"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
