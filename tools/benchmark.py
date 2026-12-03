#!/usr/bin/env python3
"""Measure how much smaller readable-web's output is than the raw HTML.

Usage: python tools/benchmark.py URL [URL ...]
Tokens are a rough estimate (characters / 4), the same as readable-web uses.
Results depend on the live page and on your network, so numbers change over time.
"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "readable-web"))
import readable_web as rw  # noqa: E402

DEFAULT = ["https://example.com/", "https://en.wikipedia.org/wiki/Lisbon",
           "https://docs.python.org/3/library/html.parser.html",
           "https://www.gov.uk/"]


def main():
    urls = sys.argv[1:] or DEFAULT
    print("| Page | Raw HTML | Raw tokens (est.) | Clean tokens (est.) | Smaller by | Time |")
    print("|---|---|---|---|---|---|")
    for u in urls:
        try:
            t0 = time.time()
            html, final, status, _ = rw.fetch(u)
            res = rw.extract(html, final)
            dt = time.time() - t0
        except Exception as e:  # network errors are expected in some places
            print("| %s | error: %s | | | | |" % (u, e))
            continue
        raw_t = rw.estimate_tokens(html)
        clean_t = rw.estimate_tokens(res["markdown"])
        print("| %s | %s KB | %s | %s | %.0f%% | %.1fs |" % (
            u, "{:,}".format(len(html.encode("utf-8")) // 1024), "{:,}".format(raw_t),
            "{:,}".format(clean_t), 100 * (1 - clean_t / max(raw_t, 1)), dt))


if __name__ == "__main__":
    main()
