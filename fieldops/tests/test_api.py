import json
import sys
import threading
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from fieldops.storage import Storage  # noqa: E402
from fieldops.server import make_handler  # noqa: E402
from http.server import ThreadingHTTPServer  # noqa: E402


def _start(tmp_path):
    storage = Storage(tmp_path / "test.db")
    srv = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(storage))
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    return srv, srv.server_address[1]


def test_api_health_and_index(tmp_path):
    srv, port = _start(tmp_path)
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
            assert json.loads(r.read())["status"] == "ok"
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/") as r:
            assert b"FieldOps" in r.read()
    finally:
        srv.shutdown(); srv.server_close()


def test_api_estimate_and_save(tmp_path):
    srv, port = _start(tmp_path)
    try:
        payload = {"text": "Срочный ремонт плоской кровли 300 м², 2 воронки", "client": "Тест", "save": True}
        req = urllib.request.Request(
            f"http://127.0.0.1:{port}/api/estimate",
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req) as r:
            data = json.loads(r.read())
        assert data["saved_id"] == 1
        assert data["estimate"]["total_with_vat"] > 0
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/requests") as r:
            rows = json.loads(r.read())
        assert len(rows) == 1
        assert rows[0]["client"] == "Тест"
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/offers/1.html") as r:
            html = r.read().decode()
        assert "ИТОГО с НДС" in html and "Тест" in html
    finally:
        srv.shutdown(); srv.server_close()


def test_api_validation(tmp_path):
    srv, port = _start(tmp_path)
    try:
        req = urllib.request.Request(
            f"http://127.0.0.1:{port}/api/estimate",
            data=json.dumps({"text": ""}).encode(),
            headers={"Content-Type": "application/json"}, method="POST")
        try:
            urllib.request.urlopen(req)
            assert False, "expected 400"
        except urllib.error.HTTPError as e:
            assert e.code == 400
    finally:
        srv.shutdown(); srv.server_close()
