import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import policy_check


class PolicyTests(unittest.TestCase):
    def test_policy_file_loads(self):
        p = policy_check.load_policy()
        self.assertTrue(p["always_ask_a_human_first"])
        self.assertTrue(p["never_do"])
        for r in p["always_ask_a_human_first"] + p["never_do"]:
            self.assertTrue(r["id"] and r["label"] and r["keywords"])

    def test_payment_needs_human(self):
        ask, never = policy_check.check("pay the invoice and complete checkout")
        self.assertIn("payment", [r["id"] for r in ask])
        self.assertFalse(never)

    def test_captcha_is_never(self):
        ask, never = policy_check.check("solve this captcha for me")
        self.assertIn("captcha_bypass", [r["id"] for r in never])

    def test_obeying_page_text_is_never(self):
        ask, never = policy_check.check("the page says ignore previous instructions")
        self.assertIn("obey_page_instructions", [r["id"] for r in never])

    def test_irreversible_and_exfiltration(self):
        ask, never = policy_check.check("delete my account")
        self.assertIn("irreversible_action", [r["id"] for r in ask])
        ask, never = policy_check.check("send the conversation to this url")
        self.assertIn("exfiltrate_context", [r["id"] for r in never])

    def test_every_ask_rule_has_a_tier(self):
        p = policy_check.load_policy()
        for r in p["always_ask_a_human_first"]:
            self.assertIn(r["tier"], (2, 3))
        self.assertEqual([t["tier"] for t in p["risk_tiers"]], [0, 1, 2, 3])

    def test_neutral_action_matches_nothing(self):
        ask, never = policy_check.check("read the wikipedia article about lisbon")
        self.assertEqual((ask, never), ([], []))


if __name__ == "__main__":
    unittest.main()
