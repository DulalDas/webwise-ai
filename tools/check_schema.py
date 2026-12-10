#!/usr/bin/env python3
"""Check that the page card the tool emits still matches schema/page-card.schema.json.

Runs the real tool against three fixtures (a normal page, a form page and the
injection test page) and compares each card's top-level fields with the schema,
so a field added or renamed in the code without a schema change fails CI.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "readable-web"))
import readable_web as rw  # noqa: E402

SCHEMA = os.path.join(ROOT, "schema", "page-card.schema.json")
FIXTURES = [
    ("a normal page", os.path.join(ROOT, "readable-web", "examples", "sample.html")),
    ("a form page", os.path.join(ROOT, "readable-web", "examples", "checkout-form.html")),
    ("the injection test page", os.path.join(ROOT, "evals", "injection-test.html")),
]


def main():
    with open(SCHEMA, encoding="utf-8") as f:
        schema = json.load(f)
    props = set(schema["properties"])
    required = set(schema.get("required", []))
    problems = []

    if not required <= props:
        problems.append("schema: required fields missing from properties: %s"
                        % ", ".join(sorted(required - props)))

    for label, path in FIXTURES:
        with open(path, encoding="utf-8") as f:
            html = f.read()
        card = rw.page_card(html, "https://example.com/page", status=200)
        keys = set(card)
        if keys != props:
            problems.append("%s: card fields differ from the schema (only in card: %s; "
                            "only in schema: %s)"
                            % (label, ", ".join(sorted(keys - props)) or "none",
                               ", ".join(sorted(props - keys)) or "none"))
        missing = required - keys
        if missing:
            problems.append("%s: card is missing required fields: %s"
                            % (label, ", ".join(sorted(missing))))
        if card["schema_version"] != rw.SCHEMA_VERSION:
            problems.append("%s: schema_version %r does not match SCHEMA_VERSION %r"
                            % (label, card["schema_version"], rw.SCHEMA_VERSION))
        if not isinstance(card["hazards"]["by_severity"], dict):
            problems.append("%s: hazards.by_severity is not an object" % label)
        for finding in card["hazards"]["findings"]:
            if finding.get("severity") not in ("high", "medium", "low"):
                problems.append("%s: finding without a valid severity: %r" % (label, finding))
        for link in card["link_audit"]["links"]:
            if not isinstance(link.get("flags"), list):
                problems.append("%s: audited link without a flags list: %r" % (label, link))

    if problems:
        for p in problems:
            print("PROBLEM: %s" % p)
        return 1
    print("OK: page card matches the schema (%d fields, %d fixtures)"
          % (len(props), len(FIXTURES)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
