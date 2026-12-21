# -*- coding: utf-8 -*-
"""FieldOps HTTP-сервер (стандартная библиотека): UI + JSON API + HTML КП.

Запуск: python3 -m fieldops.server --host 127.0.0.1 --port 8099 --db fieldops/data/fieldops.db
"""
from __future__ import annotations

import argparse
import json
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from .engine import process
from .storage import Storage

TEMPLATES = Path(__file__).resolve().parent / "templates"


def make_handler(storage: Storage):
    index_html = (TEMPLATES / "index.html").read_bytes()

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, fmt, *args):  # quiet
            pass

        def _send(self, code: int, body: bytes, content_type: str = "application/json; charset=utf-8"):
            self.send_response(code)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _json(self, code: int, data):
            self._send(code, json.dumps(data, ensure_ascii=False).encode("utf-8"))

        def do_GET(self):
            path = urlparse(self.path).path
            if path in ("/", "/index.html"):
                return self._send(200, index_html, "text/html; charset=utf-8")
            if path == "/api/health":
                return self._json(200, {"status": "ok", "service": "fieldops"})
            if path == "/api/requests":
                return self._json(200, storage.list_requests())
            m = re.match(r"^/api/offers/(\d+)\.html$", path)
            if m:
                rec = storage.get_request(int(m.group(1)))
                if not rec:
                    return self._json(404, {"error": "not found"})
                return self._send(200, rec["payload"]["offer_html"].encode("utf-8"), "text/html; charset=utf-8")
            m = re.match(r"^/api/requests/(\d+)$", path)
            if m:
                rec = storage.get_request(int(m.group(1)))
                return self._json(200, rec) if rec else self._json(404, {"error": "not found"})
            return self._json(404, {"error": "not found"})

        def do_POST(self):
            if urlparse(self.path).path != "/api/estimate":
                return self._json(404, {"error": "not found"})
            length = int(self.headers.get("Content-Length", "0") or 0)
            if length > 100_000:
                return self._json(413, {"error": "payload too large"})
            try:
                body = json.loads(self.rfile.read(length).decode("utf-8") or "{}")
            except (ValueError, UnicodeDecodeError):
                return self._json(400, {"error": "invalid json"})
            text = str(body.get("text", ""))[:5000]
            client = str(body.get("client", "Заказчик"))[:200]
            offer_no = str(body.get("offer_no", "FO-001"))[:40]
            if not text.strip():
                return self._json(400, {"error": "text is required"})
            result = process(text, client=client, offer_no=offer_no)
            result["saved_id"] = None
            if body.get("save"):
                result["saved_id"] = storage.save_request(client, text, result)
            return self._json(200, result)

    return Handler


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8099)
    ap.add_argument("--db", default=str(Path(__file__).resolve().parent / "data" / "fieldops.db"))
    args = ap.parse_args()
    storage = Storage(args.db)
    srv = ThreadingHTTPServer((args.host, args.port), make_handler(storage))
    print(f"FieldOps demo: http://{args.host}:{args.port}/ (db={args.db})")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()


if __name__ == "__main__":
    main()
