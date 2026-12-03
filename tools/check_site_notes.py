#!/usr/bin/env python3
"""Re-check the URLs in the site notes and report what changed.

Fetches every URL mentioned in sites/*.md (backtick code and Markdown links)
and prints a status table. Report-only: exit code is always 0, so CI can run
it on a schedule without failing the build. Sites change; a failing URL is a
lead for a pull request, not a build error.

Usage:
    python tools/check_site_notes.py            # check all notes
    python tools/check_site_notes.py --domain irctc.co.in
"""
import os
import re
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SDIR = os.path.join(ROOT, "sites")
USER_AGENT = "webwise-ai-site-checker (+https://github.com/DulalDas/webwise-ai)"

URL_PAT = re.compile(r"https?://[^\s)\]`\"'<]+")


def extract_urls(text):
    """URLs mentioned in a site note, in order, without duplicates."""
    seen, urls = set(), []
    for u in URL_PAT.findall(text):
        u = u.rstrip(".,;")
        if u not in seen:
            seen.add(u)
            urls.append(u)
    return urls


def check_url(url, timeout=15):
    """HTTP status for a URL, or a short error string."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT},
                                 method="HEAD")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return str(resp.status)
    except urllib.error.HTTPError as e:
        if e.code == 405:  # HEAD not allowed: try GET
            try:
                req = urllib.request.Request(url,
                                             headers={"User-Agent": USER_AGENT})
                with urllib.request.urlopen(req, timeout=timeout) as resp:
                    return str(resp.status)
            except urllib.error.HTTPError as e2:
                return str(e2.code)
            except Exception as e2:
                return type(e2).__name__
        return str(e.code)
    except Exception as e:
        return type(e).__name__


def main(argv):
    domains = None
    if "--domain" in argv:
        domains = {argv[argv.index("--domain") + 1] + ".md"}
    notes = sorted(fn for fn in os.listdir(SDIR)
                   if fn.endswith(".md") and fn not in ("README.md", "TEMPLATE.md")
                   and (domains is None or fn in domains))
    total, problems = 0, 0
    for fn in notes:
        with open(os.path.join(SDIR, fn), encoding="utf-8") as f:
            urls = extract_urls(f.read())
        if not urls:
            continue
        print("%s:" % fn[:-3])
        for u in urls:
            status = check_url(u)
            total += 1
            flag = ""
            if not status.startswith(("2", "3")):
                problems += 1
                flag = "  <- check this note"
            print("  %s  %s%s" % (status, u, flag))
    print("\n%d URLs checked, %d need a look. Exit code is always 0: "
          "this report is a lead, not a failure." % (total, problems))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
