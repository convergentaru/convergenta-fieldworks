#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CLI для FieldOps: разбор заявки и генерация КП."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from fieldops.engine import process  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--text", required=True, help="Текст заявки клиента")
    ap.add_argument("--client", default="Заказчик")
    ap.add_argument("--offer-no", default="FO-001")
    ap.add_argument("--out-html", default=None)
    ap.add_argument("--out-json", default=None)
    args = ap.parse_args()
    result = process(args.text, client=args.client, offer_no=args.offer_no)
    print(result["offer_text"])
    if args.out_html:
        Path(args.out_html).write_text(result["offer_html"], encoding="utf-8")
    if args.out_json:
        Path(args.out_json).write_text(json.dumps(result["estimate"], ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
