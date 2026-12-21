# -*- coding: utf-8 -*-
"""Хранилище заявок (SQLite, стандартная библиотека)."""
from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path


class Storage:
    def __init__(self, db_path: str | Path):
        self.db_path = str(db_path)
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        self._init()

    def _conn(self):
        con = sqlite3.connect(self.db_path)
        con.row_factory = sqlite3.Row
        return con

    def _init(self):
        with self._conn() as con:
            con.execute(
                """CREATE TABLE IF NOT EXISTS requests (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    created_at TEXT NOT NULL,
                    client TEXT,
                    raw_text TEXT,
                    payload_json TEXT
                )"""
            )

    def save_request(self, client: str, raw_text: str, payload: dict) -> int:
        now = datetime.now(timezone.utc).isoformat()
        with self._conn() as con:
            cur = con.execute(
                "INSERT INTO requests (created_at, client, raw_text, payload_json) VALUES (?,?,?,?)",
                (now, client, raw_text, json.dumps(payload, ensure_ascii=False)),
            )
            return int(cur.lastrowid)

    def list_requests(self, limit: int = 50) -> list[dict]:
        with self._conn() as con:
            rows = con.execute(
                "SELECT id, created_at, client, raw_text, payload_json FROM requests ORDER BY id DESC LIMIT ?",
                (limit,),
            ).fetchall()
        out = []
        for r in rows:
            payload = json.loads(r["payload_json"])
            out.append({
                "id": r["id"], "created_at": r["created_at"], "client": r["client"],
                "raw_text": r["raw_text"],
                "total_with_vat": payload.get("estimate", {}).get("total_with_vat"),
                "requires_clarification": payload.get("estimate", {}).get("request", {}).get("requires_clarification"),
            })
        return out

    def get_request(self, request_id: int) -> dict | None:
        with self._conn() as con:
            r = con.execute("SELECT * FROM requests WHERE id = ?", (request_id,)).fetchone()
        if not r:
            return None
        return {
            "id": r["id"], "created_at": r["created_at"], "client": r["client"],
            "raw_text": r["raw_text"], "payload": json.loads(r["payload_json"]),
        }
