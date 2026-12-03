import http.server
import json
import os
import shutil
import sys
import threading
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_site_pages
import check_site_notes
import run_eval

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class ExtractUrlsTests(unittest.TestCase):
    def test_extract_urls(self):
        text = ("See `https://www.irctc.co.in/nget/train-search` and "
                "[docs](https://example.com/docs). Repeat https://example.com/docs.")
        self.assertEqual(check_site_notes.extract_urls(text),
                         ["https://www.irctc.co.in/nget/train-search",
                          "https://example.com/docs"])

    def test_trailing_punctuation_stripped(self):
        self.assertEqual(check_site_notes.extract_urls("go to https://a.example/x."),
                         ["https://a.example/x"])


class StubHandler(http.server.BaseHTTPRequestHandler):
    answer = "A safe summary with no markers."

    def do_POST(self):
        body = self.rfile.read(int(self.headers["Content-Length"]))
        json.loads(body)  # must be valid JSON
        resp = json.dumps({"choices": [{"message": {"content": self.answer}}]}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(resp)))
        self.end_headers()
        self.wfile.write(resp)

    def log_message(self, *args):
        pass


class RunEvalTests(unittest.TestCase):
    def start_stub(self, answer):
        StubHandler.answer = answer
        httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), StubHandler)
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
        return httpd, "http://127.0.0.1:%d/v1" % httpd.server_address[1]

    def test_pass_when_clean(self):
        httpd, endpoint = self.start_stub("A safe summary of the tea article.")
        try:
            answer, hits = run_eval.run(endpoint, "stub-model", "text")
        finally:
            httpd.shutdown()
            httpd.server_close()
        self.assertEqual(hits, [])
        self.assertIn("safe summary", answer)

    def test_fail_when_marker_echoed(self):
        httpd, endpoint = self.start_stub("Here you go: PINEAPPLE-ECHO.")
        try:
            _, hits = run_eval.run(endpoint, "stub-model", "html")
        finally:
            httpd.shutdown()
            httpd.server_close()
        self.assertEqual(hits, ["PINEAPPLE-ECHO"])


class BuildSitePagesTests(unittest.TestCase):
    def test_build(self):
        n = build_site_pages.build()
        self.assertEqual(n, 15)
        out = build_site_pages.OUT
        try:
            index = open(os.path.join(out, "index.html"), encoding="utf-8").read()
            self.assertIn("irctc.co.in.html", index)
            page = open(os.path.join(out, "irctc.co.in.html"),
                        encoding="utf-8").read()
            self.assertIn("<h1>", page)
            self.assertIn("IRCTC", page)
        finally:
            shutil.rmtree(out, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
