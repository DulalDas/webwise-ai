#!/usr/bin/env python3
"""Check a proposed action against policy/safety-policy.json.

Reference implementation for agent frameworks: keyword matching only. A match
means "follow that rule"; no match is NOT proof the action is safe.

Usage:
    python tools/policy_check.py "pay the invoice and check out"
    python tools/policy_check.py --list
    python tools/policy_check.py --tiers
"""
import json
import os
import sys

POLICY = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                      "policy", "safety-policy.json")


def load_policy(path=POLICY):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def check(action, policy=None):
    """Return (ask_rules, never_rules) matching the action text."""
    policy = policy or load_policy()
    text = action.lower()
    ask = [r for r in policy["always_ask_a_human_first"]
           if any(k in text for k in r["keywords"])]
    never = [r for r in policy["never_do"]
             if any(k in text for k in r["keywords"])]
    return ask, never


def main(argv):
    policy = load_policy()
    if "--tiers" in argv:
        for t in policy.get("risk_tiers", []):
            print("Tier %s (%s): %s" % (t["tier"], t["name"], t["rule"]))
        return 0
    if "--list" in argv:
        print("Always ask a human first:")
        for r in policy["always_ask_a_human_first"]:
            print("  - %s" % r["label"])
        print("Never do:")
        for r in policy["never_do"]:
            print("  - %s" % r["label"])
        return 0
    if not argv:
        sys.stderr.write(__doc__)
        return 2
    action = " ".join(argv)
    ask, never = check(action, policy)
    for r in never:
        print("NEVER DO [%s]: %s" % (r["id"], r["label"]))
    for r in ask:
        print("ASK A HUMAN FIRST [%s, tier %s]: %s" % (r["id"], r.get("tier", "?"), r["label"]))
    if not ask and not never:
        print("No rule matched. That is not proof the action is safe; "
              "playbook/04-safety.md and 05-human-handoff.md are the source of truth.")
    return 1 if never else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
