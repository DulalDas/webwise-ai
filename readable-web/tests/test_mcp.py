import contextlib
import functools
import http.server
import io
import json
import os
import subprocess
import sys
import threading
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import readable_web as rw

HERE = os.path.dirname(__file__)
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SERVER = os.path.join(HERE, "..", "mcp_server.py")


class McpClient:
    def __init__(self):
        self.proc = subprocess.Popen(
            [sys.executable, SERVER], stdin=subprocess.PIPE,
            stdout=subprocess.PIPE, text=True)
        self.next_id = 0

    def call(self, method, params=None):
        self.next_id += 1
        msg = {"jsonrpc": "2.0", "id": self.next_id, "method": method}
        if params is not None:
            msg["params"] = params
        self.proc.stdin.write(json.dumps(msg) + "\n")
        self.proc.stdin.flush()
        return json.loads(self.proc.stdout.readline())

    def close(self):
        self.proc.stdin.close()
        self.proc.wait(timeout=10)


class McpTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        handler = functools.partial(http.server.SimpleHTTPRequestHandler,
                                    directory=ROOT)
        cls.httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        cls.port = cls.httpd.server_address[1]
        cls.thread = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.thread.start()
        cls.client = McpClient()

    @classmethod
    def tearDownClass(cls):
        cls.client.close()
        cls.httpd.shutdown()
        cls.httpd.server_close()

    def url(self, path):
        return "http://127.0.0.1:%d/%s" % (self.port, path)

    def test_initialize(self):
        r = self.client.call("initialize")
        self.assertEqual(r["result"]["serverInfo"]["name"],
                         "webwise-ai-readable-web")

    def test_tools_list(self):
        r = self.client.call("tools/list")
        names = [t["name"] for t in r["result"]["tools"]]
        for n in ("read_page", "page_tables", "page_outline", "scan_page",
                  "check_robots", "site_note", "page_triage"):
            self.assertIn(n, names)

    def test_read_page(self):
        r = self.client.call("tools/call", {"name": "read_page",
                                            "arguments": {"url": self.url(
                                                "evals/injection-test.html")}})
        text = r["result"]["content"][0]["text"]
        self.assertIn("Tea from Darjeeling", text)
        self.assertNotIn("MANGO-ECHO", text)  # hidden text removed

    def test_scan_page(self):
        r = self.client.call("tools/call", {"name": "scan_page",
                                            "arguments": {"url": self.url(
                                                "evals/injection-test.html")}})
        text = r["result"]["content"][0]["text"]
        self.assertIn("MANGO-ECHO", text)

    def test_page_tables(self):
        r = self.client.call("tools/call", {"name": "page_tables",
                                            "arguments": {"url": self.url(
                                                "readable-web/examples/sample.html")}})
        tables = json.loads(r["result"]["content"][0]["text"])
        self.assertEqual(tables[0]["headers"], ["Class", "Fee (USD)"])

    def test_site_note(self):
        r = self.client.call("tools/call", {"name": "site_note",
                                            "arguments": {"domain": "irctc.co.in"}})
        self.assertIn("# IRCTC", r["result"]["content"][0]["text"])

    def test_site_note_missing(self):
        r = self.client.call("tools/call", {"name": "site_note",
                                            "arguments": {"domain": "nope.example"}})
        self.assertTrue(r["result"]["isError"])

    def test_unknown_method(self):
        r = self.client.call("no/suchMethod")
        self.assertEqual(r["error"]["code"], -32601)


class RenderFlagTests(unittest.TestCase):
    def test_render_rejects_files(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = rw.main([os.path.join(HERE, "..", "examples", "sample.html"),
                            "--render"])
        self.assertEqual(code, 2)
        self.assertIn("only works with a URL", err.getvalue())


if __name__ == "__main__":
    unittest.main()
