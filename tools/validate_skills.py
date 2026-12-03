#!/usr/bin/env python3
"""Validate the skills: every skills/*/SKILL.md has frontmatter with a name
matching its directory and a description of at least 20 characters."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")


def main():
    problems = []
    dirs = sorted(d for d in os.listdir(SKILLS)
                  if os.path.isdir(os.path.join(SKILLS, d)))
    if not dirs:
        problems.append("no skills found")
    for d in dirs:
        path = os.path.join(SKILLS, d, "SKILL.md")
        if not os.path.exists(path):
            problems.append("%s: missing SKILL.md" % d)
            continue
        with open(path, encoding="utf-8") as f:
            text = f.read()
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
        if len(desc) < 20:
            problems.append("%s: description missing or too short" % d)
    if problems:
        for p in problems:
            print("PROBLEM: %s" % p)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
