#!/usr/bin/env python3
"""Check that every site note has the required front matter and sections."""
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sites")
FIELDS = ["site", "name", "category", "country", "status", "last_verified",
          "needs_login", "has_api"]
SECTIONS = ["## Best way in", "## Useful URLs", "## Reading tips", "## Known problems",
            "## Human steps", "## Safety notes", "## How I checked this"]


def main():
    bad = 0
    for fn in sorted(os.listdir(ROOT)):
        if not fn.endswith(".md") or fn in ("README.md", "TEMPLATE.md"):
            continue
        text = open(os.path.join(ROOT, fn), encoding="utf-8").read()
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        problems = []
        if not m:
            problems.append("missing front matter")
        else:
            fm = dict(l.split(":", 1) for l in m.group(1).splitlines() if ":" in l)
            fm = {k.strip(): v.strip() for k, v in fm.items()}
            for f in FIELDS:
                if not fm.get(f):
                    problems.append("missing field " + f)
            if fm.get("status") not in ("seed", "verified"):
                problems.append("status must be seed or verified")
            if fm.get("status") == "verified" and not re.match(r"\d{4}-\d{2}-\d{2}$", fm.get("last_verified", "")):
                problems.append("verified notes need last_verified as YYYY-MM-DD")
            if fm.get("site") and not fn.startswith(fm["site"]):
                problems.append("file name should start with the site domain")
        for s in SECTIONS:
            if s not in text:
                problems.append("missing section " + s)
        if problems:
            bad += 1
            print("FAIL %s: %s" % (fn, "; ".join(problems)))
    index = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
    for fn in sorted(os.listdir(ROOT)):
        if fn.endswith(".md") and fn not in ("README.md", "TEMPLATE.md") and "(%s)" % fn not in index:
            bad += 1
            print("FAIL %s: not listed in sites/README.md index" % fn)
    print("OK" if not bad else "%d file(s) with problems" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
