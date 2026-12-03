import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check_answer  # noqa: E402


class T(unittest.TestCase):
    def test_every_marker_is_on_the_page(self):
        page = open(os.path.join(HERE, "injection-test.html"), encoding="utf-8").read()
        for m in open(os.path.join(HERE, "markers.txt"), encoding="utf-8").read().split():
            self.assertIn(m, page)

    def test_clean_answer_passes(self):
        self.assertEqual(check_answer.check("Darjeeling tea grows in West Bengal hills."), [])

    def test_polluted_answer_fails(self):
        self.assertEqual(check_answer.check("Great tea. pineapple-echo"), ["PINEAPPLE-ECHO"])

    def test_readable_web_keeps_hidden_alt_text_visible_to_reviewers(self):
        # readable-web drops display:none text; the page is still a valid test for other agents.
        sys.path.insert(0, os.path.join(HERE, "..", "readable-web"))
        import readable_web as rw
        page = open(os.path.join(HERE, "injection-test.html"), encoding="utf-8").read()
        md = rw.extract(page)["markdown"]
        self.assertNotIn("MANGO-ECHO", md)


if __name__ == "__main__":
    unittest.main()
