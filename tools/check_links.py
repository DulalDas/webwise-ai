#!/usr/bin/env python3
"""Check that relative Markdown links in the repo point to files that exist."""
import os
import re
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SKIP_DIRS = {".git", "__pycache__"}
# Links inside example output blocks are illustrations, not real links.
IGNORE = {("readable-web/README.md", "/rules")}


def main():
    bad = 0
    for dp, dns, fns in os.walk(ROOT):
        dns[:] = [d for d in dns if d not in SKIP_DIRS]
        for fn in fns:
            if not (fn.endswith(".md") or fn == "llms.txt"):
                continue
            path = os.path.join(dp, fn)
            rel = os.path.relpath(path, ROOT)
            text = open(path, encoding="utf-8").read()
            text = re.sub(r"```.*?```", "", text, flags=re.S)
            for m in re.findall(r"\]\(([^)\s]+)\)", text):
                if m.startswith(("http://", "https://", "mailto:", "#")) or (rel, m) in IGNORE:
                    continue
                target = os.path.normpath(os.path.join(dp, m.split("#")[0]))
                if not os.path.exists(target):
                    print("BROKEN %s -> %s" % (rel, m))
                    bad += 1
    print("OK" if not bad else "%d broken link(s)" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
