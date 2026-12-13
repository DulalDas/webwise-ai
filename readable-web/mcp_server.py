#!/usr/bin/env python3
"""MCP server for readable-web: expose the tools to any MCP client over stdio.

No dependencies. Speaks JSON-RPC 2.0, one message per line, as MCP stdio
servers do. Tools:

    read_page(url, max_chars?)   clean Markdown for a page, with warnings
    page_card(url, budget?)      one JSON object: metadata, size, outline, tables,
                                 forms, audited links, hazards, text
    page_triage(url)             a compact summary to read before the page: type, risk,
                                 freshness, prices, forms, next steps
    page_tables(url)             the tables on a page, as JSON
    page_forms(url)              the forms on a page, as JSON
    page_outline(url)            the heading outline, as JSON
    scan_page(url)               hidden or instruction-like text (heuristic)
    check_robots(url)            whether robots.txt allows this tool
    site_note(domain_or_url)     this repo's site note for the site

Configure a client with something like:

    {"mcpServers": {"readable-web": {
        "command": "python",
        "args": ["/path/to/webwise-ai/readable-web/mcp_server.py"]}}}
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import readable_web as rw

PROTOCOL_VERSION = "2024-11-05"
SERVER_INFO = {"name": "webwise-ai-readable-web", "version": rw.__version__}

TOOLS = [
    {"name": "read_page",
     "description": "Read a web page as clean Markdown. Warns when the page "
                    "looks JavaScript-rendered or blocked.",
     "inputSchema": {"type": "object",
                     "properties": {"url": {"type": "string"},
                                    "max_chars": {"type": "integer"}},
                     "required": ["url"]}},
    {"name": "page_tables",
     "description": "Extract the tables of a web page as JSON.",
     "inputSchema": {"type": "object",
                     "properties": {"url": {"type": "string"}},
                     "required": ["url"]}},
    {"name": "page_outline",
     "description": "Extract the heading outline of a web page as JSON.",
     "inputSchema": {"type": "object",
                     "properties": {"url": {"type": "string"}},
                     "required": ["url"]}},
    {"name": "page_card",
     "description": "Read a page into one page card: metadata, size, outline, "
                    "tables, forms, audited links, hazard findings and the text "
                    "(schema/page-card.schema.json).",
     "inputSchema": {"type": "object",
                     "properties": {"url": {"type": "string"},
                                    "budget": {"type": "integer"}},
                     "required": ["url"]}},
    {"name": "page_triage",
     "description": "Triage a page before reading it: what kind of page it is, how "
                    "risky it is to act on, how fresh it is, its prices, forms, and "
                    "what to do next. Call this first, then read what you need.",
     "inputSchema": {"type": "object",
                     "properties": {"url": {"type": "string"}},
                     "required": ["url"]}},
    {"name": "page_forms",
     "description": "Describe the forms on a page as JSON: fields, labels, "
                    "required flags, options, submit text, password and payment hints.",
     "inputSchema": {"type": "object",
                     "properties": {"url": {"type": "string"}},
                     "required": ["url"]}},
    {"name": "scan_page",
     "description": "List hidden or instruction-like text on a web page "
                    "(heuristic, not a security filter).",
     "inputSchema": {"type": "object",
                     "properties": {"url": {"type": "string"}},
                     "required": ["url"]}},
    {"name": "check_robots",
     "description": "Check whether robots.txt allows this tool to fetch a URL.",
     "inputSchema": {"type": "object",
                     "properties": {"url": {"type": "string"}},
                     "required": ["url"]}},
    {"name": "site_note",
     "description": "Get the webwise-ai site note for a domain: how an AI "
                    "should read that site, what breaks, and what the human "
                    "must do.",
     "inputSchema": {"type": "object",
                     "properties": {"domain": {"type": "string"}},
                     "required": ["domain"]}},
]


def text_result(text, is_error=False):
    return {"content": [{"type": "text", "text": text}], "isError": is_error}


def fetch_page(url):
    html, final_url, status, _ = rw.fetch(url, timeout=20)
    return html, final_url, status


def call_tool(name, args):
    if name == "site_note":
        path = rw.find_site_note(args.get("domain", ""))
        if not path:
            notes = rw.list_site_notes()
            if notes is None:
                return text_result("No sites/ directory found. Run the server "
                                   "from the webwise-ai repository.", True)
            return text_result("No site note for %r. Available: %s"
                               % (args.get("domain"), ", ".join(notes)), True)
        with open(path, encoding="utf-8") as f:
            return text_result(f.read())
    if name == "check_robots":
        ok = rw.robots_allows(args["url"])
        answer = {True: "allowed", False: "disallowed"}.get(ok, "unknown")
        return text_result("robots.txt: %s for %s" % (answer, args["url"]))
    try:
        html, url, status = fetch_page(args["url"])
    except rw.urllib.error.HTTPError as e:
        return text_result("HTTP %s from %s. Blocked, login needed or rate "
                           "limited: do not work around it, ask the user."
                           % (e.code, args["url"]), True)
    except (rw.urllib.error.URLError, OSError) as e:
        return text_result("Could not read %s: %s" % (args["url"], e), True)
    if name == "read_page":
        res = rw.extract(html, url)
        md = res["markdown"]
        limit = args.get("max_chars") or 0
        if limit and len(md) > limit:
            md = md[:limit].rstrip() + "\n\n[truncated at %d characters]" % limit
        warns = rw.warnings_for(html, res)
        if warns:
            md += "\n\n[warnings: " + " | ".join(warns) + "]"
        return text_result(md)
    if name == "page_card":
        card = rw.page_card(html, url, requested_url=args["url"], status=status)
        budget = args.get("budget") or 0
        if budget:
            card["markdown"] = rw.smart_truncate(card["markdown"], budget)
        return text_result(json.dumps(card, ensure_ascii=False, indent=2))
    if name == "page_triage":
        card = rw.page_card(html, url, requested_url=args["url"], status=status)
        return text_result(json.dumps(rw.triage(card), ensure_ascii=False, indent=2))
    if name == "page_forms":
        return text_result(json.dumps(rw.extract(html, url)["forms"],
                                      ensure_ascii=False, indent=2))
    if name == "page_tables":
        return text_result(json.dumps(rw.extract(html, url)["tables"],
                                      ensure_ascii=False, indent=2))
    if name == "page_outline":
        return text_result(json.dumps(rw.extract(html, url)["outline"],
                                      ensure_ascii=False, indent=2))
    if name == "scan_page":
        findings = rw.scan_page(html)
        if not findings:
            return text_result("Nothing suspicious found (heuristic; not proof "
                               "the page is safe).")
        counts = rw.scan_counts(findings)
        lines = ["%d finding(s): %d high, %d medium, %d low (heuristic, review each one):"
                 % (len(findings), counts["high"], counts["medium"], counts["low"])]
        lines += ["%d. [%s] [%s] %s" % (i, f.get("severity", "low"), f["kind"], f["text"])
                  for i, f in enumerate(findings, 1)]
        return text_result("\n".join(lines))
    return text_result("Unknown tool: %s" % name, True)


def handle(msg):
    method = msg.get("method")
    if method == "initialize":
        return {"protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {}},
                "serverInfo": SERVER_INFO}
    if method == "ping":
        return {}
    if method == "tools/list":
        return {"tools": TOOLS}
    if method == "tools/call":
        params = msg.get("params") or {}
        try:
            return call_tool(params.get("name"), params.get("arguments") or {})
        except KeyError as e:
            return text_result("Missing argument: %s" % e, True)
        except Exception as e:
            return text_result("Error: %s" % e, True)
    raise ValueError("Method not found: %s" % method)


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        if msg.get("id") is None:
            continue  # notifications need no reply
        try:
            result = handle(msg)
            resp = {"jsonrpc": "2.0", "id": msg["id"], "result": result}
        except ValueError as e:
            resp = {"jsonrpc": "2.0", "id": msg["id"],
                    "error": {"code": -32601, "message": str(e)}}
        sys.stdout.write(json.dumps(resp) + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
