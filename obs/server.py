"""Localhost dashboard server. Standard library only."""
from __future__ import annotations

import json
import re
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse, parse_qs

from . import CORPUS, OUT, ROOT
from .parse import read_raw

DASHBOARD = ROOT / "dashboard" / "index.html"


def quote_spans(raw: str, quote: str) -> list[tuple[int, int]]:
    """Locate a quote in the raw text, tolerant of line breaks and '> ' reply prefixes."""
    words = [re.escape(w) for w in quote.split()]
    if not words:
        return []
    pat = r"(?:\s|>)+".join(words)
    return [(m.start(), m.end()) for m in re.finditer(pat, raw, re.I)]


class Handler(BaseHTTPRequestHandler):
    data: dict = {}

    def log_message(self, *a):
        pass

    def send(self, code: int, body: bytes, ctype: str):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, obj, code=200):
        self.send(code, json.dumps(obj).encode(), "application/json")

    def do_GET(self):
        u = urlparse(self.path)
        if u.path in ("/", "/index.html"):
            return self.send(200, DASHBOARD.read_bytes(), "text/html; charset=utf-8")
        if u.path == "/api/data":
            return self.send(200, (OUT / "data.json").read_bytes(), "application/json")
        if u.path == "/api/msg":
            mid = (parse_qs(u.query).get("id") or [""])[0]
            p = (CORPUS / mid).resolve()
            if CORPUS.resolve() not in p.parents or not p.is_file():
                return self.send_json({"error": "no such message"}, 404)
            raw = read_raw(p)
            data = json.loads((OUT / "data.json").read_text())
            cites = []
            for proc in data["processes"]:
                for e in proc["evidence"]:
                    if e["msg"] == mid:
                        cites.append({"process": proc["id"], "name": proc["name"],
                                      "quote": e["quote"], "spans": quote_spans(raw, e["quote"])})
            for a in data["artifacts"]:
                for c in a["citations"]:
                    if c["msg"] == mid:
                        cites.append({"process": a["process_id"], "name": "artifact: " + a["title"],
                                      "quote": c["quote"], "spans": quote_spans(raw, c["quote"])})
            return self.send_json({"id": mid, "raw": raw, "citations": cites})
        if u.path.startswith("/artifacts/"):
            p = (OUT / u.path.lstrip("/")).resolve()
            if (OUT / "artifacts").resolve() in p.parents and p.is_file():
                return self.send(200, p.read_bytes(), "text/markdown; charset=utf-8")
        if u.path == "/report.md":
            return self.send(200, (OUT / "report.md").read_bytes(), "text/markdown; charset=utf-8")
        self.send(404, b"not found", "text/plain")


def make_server(port: int) -> ThreadingHTTPServer:
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def serve(port: int = 8765):
    srv = make_server(port)
    print(f"dashboard: http://127.0.0.1:{port}")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
