#!/usr/bin/env python3
"""Validate the skills.

Every skills/*/SKILL.md must have:
- frontmatter whose name matches its directory (lowercase letters, digits, hyphens),
- a one-line description of 20 to 1024 characters with no angle brackets,
- the credit line the project owner asks for,
- relative `references/...` paths that point at files that exist.

The master skill, web-use-rules, must also mention every other skill by name,
so the router never falls out of date.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
CREDIT = ("Created by", "Dulal Das")
FACEBOOK = "https://www.facebook.com/share/1CJkZsQtna/"
MASTER = "web-use-rules"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def main():
    problems = []
    dirs = sorted(d for d in os.listdir(SKILLS)
                  if os.path.isdir(os.path.join(SKILLS, d)))
    if not dirs:
        problems.append("no skills found")
    texts = {}
    for d in dirs:
        base = os.path.join(SKILLS, d)
        path = os.path.join(base, "SKILL.md")
        if not os.path.exists(path):
            problems.append("%s: missing SKILL.md" % d)
            continue
        with open(path, encoding="utf-8") as f:
            text = f.read()
        texts[d] = text
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if not m:
            problems.append("%s: no frontmatter" % d)
            continue
        fm = dict(line.split(":", 1) for line in m.group(1).splitlines()
                  if ":" in line)
        name = fm.get("name", "").strip()
        desc = fm.get("description", "").strip()
        if name != d:
            problems.append("%s: frontmatter name %r does not match the directory" % (d, name))
        if not NAME_RE.match(d):
            problems.append("%s: directory name must be lowercase letters, digits and hyphens" % d)
        if len(desc) < 20:
            problems.append("%s: description missing or too short" % d)
        if len(desc) > 1024:
            problems.append("%s: description is %d characters, the limit is 1024" % (d, len(desc)))
        if "<" in desc or ">" in desc:
            problems.append("%s: description must not contain angle brackets" % d)
        if not all(part in text for part in CREDIT):
            problems.append("%s: missing the credit line 'Created by Dulal Das'" % d)
        if FACEBOOK not in text:
            problems.append("%s: missing the credit link %s" % (d, FACEBOOK))
        body = text[m.end():]
        for ref in sorted(set(re.findall(r"`(references/[A-Za-z0-9_./-]+)`", body))):
            if not os.path.exists(os.path.join(base, ref)):
                problems.append("%s: points at %s, which does not exist" % (d, ref))
    if MASTER in texts:
        for d in dirs:
            if d != MASTER and ("`%s`" % d) not in texts[MASTER]:
                problems.append("%s: the master skill does not route to `%s`" % (MASTER, d))
    else:
        problems.append("master skill %s is missing" % MASTER)
    if problems:
        for p in problems:
            print("PROBLEM: %s" % p)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
