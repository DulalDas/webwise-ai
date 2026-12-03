import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import readable_web as rw

HERE = os.path.dirname(__file__)
SAMPLE = open(os.path.join(HERE, "..", "examples", "sample.html"), encoding="utf-8").read()


class Tests(unittest.TestCase):
    def setUp(self):
        self.r = rw.extract(SAMPLE, "https://example.com/fees")

    def test_removes_boilerplate(self):
        md = self.r["markdown"]
        for bad in ("cookies", "Copyright", "ignore this", "Hidden text"):
            self.assertNotIn(bad, md)

    def test_keeps_content(self):
        md = self.r["markdown"]
        self.assertIn("# Reservation fees", md)
        self.assertIn("**class**", md)
        self.assertIn("fee = base + gst", md)

    def test_table(self):
        t = self.r["tables"][0]
        self.assertEqual(t["headers"], ["Class", "Fee (INR)"])
        self.assertEqual(t["rows"][1], ["AC 3 Tier", "40"])
        self.assertEqual(t["caption"], "Fees by class")

    def test_links_absolute(self):
        self.assertEqual(self.r["links"][0]["url"], "https://example.com/rules")

    def test_outline(self):
        self.assertEqual([h["text"] for h in self.r["outline"]],
                         ["Reservation fees", "Fee table", "Notes"])

    def test_meta(self):
        self.assertEqual(self.r["meta"]["lang"], "en")
        self.assertEqual(self.r["meta"]["canonical"], "https://example.com/fees")

    def test_js_warning(self):
        html = '<html><body><div id="root"></div><noscript>enable javascript</noscript></body></html>'
        res = rw.extract(html)
        self.assertTrue(rw.warnings_for(html, res))

    def test_no_links_option(self):
        res = rw.extract(SAMPLE, "https://example.com/", keep_links=False)
        self.assertNotIn("](", res["markdown"].split("Fee table")[0])


class RobotsTests(unittest.TestCase):
    RULES = "User-agent: *\nDisallow: /private/\n"

    def test_disallowed(self):
        self.assertFalse(rw.robots_allows("https://x.test/private/a", rules_text=self.RULES))

    def test_allowed(self):
        self.assertTrue(rw.robots_allows("https://x.test/public/a", rules_text=self.RULES))

    def test_specific_agent_block(self):
        rules = "User-agent: readable-web\nDisallow: /\n"
        self.assertFalse(rw.robots_allows("https://x.test/a", rules_text=rules))


if __name__ == "__main__":
    unittest.main()
