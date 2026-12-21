# -*- coding: utf-8 -*-
"""FieldOps: разбор заявки, расчёт сметы и генерация коммерческого предложения.

Всё на стандартной библиотеке Python. Разбор текста — правила (без внешних API);
при наличии локальной LLM можно добавить необязательный слой извлечения полей.
"""
from __future__ import annotations

import html
import re
from dataclasses import dataclass, asdict, field
from datetime import date, timedelta
from typing import Optional

from .catalog import PRICE_BOOK_RUB, VAT_RATE, MIN_ORDER_RUB, OFFER_VALIDITY_DAYS, COMPANY


@dataclass
class ParsedRequest:
    raw_text: str
    area_m2: Optional[float] = None
    linear_m: Optional[float] = None
    drains: int = 0
    work_type: str = "repair_1_layer"
    urgency: bool = False
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    contact: Optional[str] = None
    requires_clarification: bool = False
    clarification_questions: list = field(default_factory=list)


@dataclass
class EstimateLine:
    code: str
    name: str
    qty: float
    unit: str
    unit_price: float
    sum: float


@dataclass
class Estimate:
    request: ParsedRequest
    lines: list
    subtotal: float
    min_order_adjustment: float
    vat_rate: float
    vat: float
    total_with_vat: float
    total: float
    currency: str = "RUB"
    disclaimer: str = ("Предварительный расчёт по плановым расценкам. Не является публичной "
                       "офертой; итоговая смета уточняется после осмотра объекта.")


def _find_number_before(text: str, units: list[str]) -> Optional[float]:
    pattern = r"(\d[\d\s]*(?:[.,]\d+)?)\s*(?:" + "|".join(units) + r")"
    m = re.search(pattern, text, re.I)
    if not m:
        return None
    raw = m.group(1).replace(" ", "").replace(",", ".")
    try:
        return float(raw)
    except ValueError:
        return None


def _many(text: str, units: list[str]) -> Optional[float]:
    return _find_number_before(text, units)


def parse_request(text: str) -> ParsedRequest:
    raw = (text or "").strip()
    low = raw.lower().replace("ё", "е")
    req = ParsedRequest(raw_text=raw)
    req.area_m2 = _many(low, [r"м2", r"м²", r"кв\.?\s*м", r"квадратн\w*\s+метр\w*"])
    req.linear_m = _many(low, [r"м\.?п\.?", r"погонн\w*\s+метр\w*"])
    # количество воронок
    m = re.search(r"(\d+)\s*(?:шт\.?\s*)?ворон", low)
    if m:
        req.drains = int(m.group(1))
    elif "воронк" in low:
        req.drains = 2

    if re.search(r"обследован|диагност|аудит кровл|осмотр|экспертиз", low):
        req.work_type = "inspection"
    elif re.search(r"замен|капитальн|полност|под ключ", low):
        req.work_type = "replacement"
    elif re.search(r"авари|срочн|теч|протечк|потек|затоп", low):
        req.work_type = "repair_1_layer"
        req.urgency = True
    elif re.search(r"ремонт", low):
        req.work_type = "repair_2_layers" if req.area_m2 and req.area_m2 > 100 else "repair_1_layer"
    else:
        req.work_type = "repair_1_layer"

    if re.search(r"срочн|авари|сегодня|завтра|24\s*ч", low):
        req.urgency = True

    m = re.search(r"(?:\+7|8)[\s\-()]*\d{3}[\s\-()]*\d{3}[\s\-]*\d{2}[\s\-]*\d{2}", raw)
    if m:
        req.phone = m.group(0)
    m = re.search(r"[\w.+-]+@[\w-]+\.[\w.-]+", raw)
    if m:
        req.email = m.group(0)
    m = re.search(r"(?:адрес|объект)\s*[:\-]\s*([^\n;]+)", raw, re.I)
    if m:
        addr = m.group(1).strip()
        addr = re.split(r"\s+(?:тел|телефон|контакт|e-mail|почта)[.:\s]", addr, maxsplit=1, flags=re.I)[0]
        addr = re.sub(r"[.,;\s]+$", "", addr)
        req.address = addr[:200]

    if req.work_type != "inspection" and not req.area_m2:
        req.requires_clarification = True
        req.clarification_questions.append("Уточните площадь кровли в м² (например: «300 м²»).")
    if req.area_m2 is not None and req.area_m2 > 10000:
        req.requires_clarification = True
        req.clarification_questions.append("Площадь больше 10 000 м² — нужен выезд инженера для уточнения объёма.")
    return req


def calculate_estimate(req: ParsedRequest) -> Estimate:
    lines: list[EstimateLine] = []

    def add(code: str, qty: float) -> None:
        if qty <= 0:
            return
        item = PRICE_BOOK_RUB[code]
        lines.append(EstimateLine(code=code, name=item["name"], qty=round(qty, 2), unit=item["unit"],
                                  unit_price=item["price"], sum=round(qty * item["price"], 2)))

    if req.work_type == "inspection":
        add("inspection", 1)
    elif req.area_m2:
        area = req.area_m2
        if req.work_type == "replacement":
            add("demolition", area)
            add("replacement", area)
        elif req.work_type == "repair_2_layers":
            add("demolition", area * 0.2)
            add("repair_2_layers", area)
        else:
            add("repair_1_layer", area)
        if req.linear_m:
            add("flashing", req.linear_m)
        if req.drains:
            add("drain_cleaning", req.drains)
        if req.urgency:
            add("urgency", 1)

    subtotal = round(sum(l.sum for l in lines), 2)
    if req.work_type == "inspection":
        min_adj = 0.0
    else:
        min_adj = max(0.0, MIN_ORDER_RUB - subtotal) if subtotal > 0 else 0.0
    base = subtotal + min_adj
    vat = round(base * VAT_RATE, 2)
    total = round(base + vat, 2)
    return Estimate(
        request=req,
        lines=lines,
        subtotal=round(base, 2),
        min_order_adjustment=round(min_adj, 2),
        vat_rate=VAT_RATE,
        vat=vat,
        total_with_vat=total,
        total=total,
    )


def _fmt(n: float) -> str:
    return f"{n:,.2f}".replace(",", " ").replace(".", ",")


def offer_text(est: Estimate, client: str = "Заказчик", offer_no: str = "FO-001",
               offer_date: Optional[str] = None) -> str:
    offer_date = offer_date or date.today().isoformat()
    valid_until = (date.fromisoformat(offer_date) + timedelta(days=OFFER_VALIDITY_DAYS)).isoformat()
    req = est.request
    lines = [
        f"КОММЕРЧЕСКОЕ ПРЕДЛОЖЕНИЕ {offer_no} от {offer_date}",
        f"{COMPANY['name']} — {COMPANY['tagline']}",
        f"Клиент: {client}",
        "",
        f"Тип работ: {req.work_type}; площадь: {req.area_m2 or '—'} м²; срочность: {'да' if req.urgency else 'нет'}",
        "",
        "Состав работ:",
    ]
    if not est.lines:
        lines.append(" - (недостаточно данных для расчёта)")
    for l in est.lines:
        lines.append(f" - {l.name}: {l.qty:g} {l.unit} × {_fmt(l.unit_price)} ₽ = {_fmt(l.sum)} ₽")
    lines += [
        "",
        f"Итого без НДС: {_fmt(est.subtotal)} ₽",
        f"НДС {int(est.vat_rate * 100)}%: {_fmt(est.vat)} ₽",
        f"ИТОГО с НДС: {_fmt(est.total_with_vat)} ₽",
        f"Срок действия: до {valid_until}",
        "",
        est.disclaimer,
    ]
    if req.requires_clarification:
        lines += ["", "Требуется уточнение:"] + [f" - {q}" for q in req.clarification_questions]
    return "\n".join(lines)


def offer_html(est: Estimate, client: str = "Заказчик", offer_no: str = "FO-001",
               offer_date: Optional[str] = None) -> str:
    offer_date = offer_date or date.today().isoformat()
    valid_until = (date.fromisoformat(offer_date) + timedelta(days=OFFER_VALIDITY_DAYS)).isoformat()
    rows = "".join(
        f"<tr><td>{html.escape(l.name)}</td><td style='text-align:right'>{l.qty:g}</td>"
        f"<td>{html.escape(l.unit)}</td><td style='text-align:right'>{_fmt(l.unit_price)}</td>"
        f"<td style='text-align:right'>{_fmt(l.sum)}</td></tr>"
        for l in est.lines
    ) or "<tr><td colspan='5'>Недостаточно данных для расчёта</td></tr>"
    clar = ""
    if est.request.requires_clarification:
        clar = "<div class='warn'><b>Требуется уточнение:</b><ul>" + "".join(
            f"<li>{html.escape(q)}</li>" for q in est.request.clarification_questions) + "</ul></div>"
    return f"""<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><title>КП {html.escape(offer_no)}</title>
<style>
body{{font-family:"DejaVu Sans",Arial,sans-serif;max-width:820px;margin:32px auto;padding:0 20px;color:#1f2937}}
h1{{font-size:22px;margin-bottom:4px}} .muted{{color:#6b7280;font-size:13px}}
table{{width:100%;border-collapse:collapse;margin-top:16px;font-size:14px}}
th,td{{border-bottom:1px solid #e5e7eb;padding:8px 6px;text-align:left}} th{{color:#6b7280;font-size:12px}}
.tot td{{font-weight:700;border-top:2px solid #1f2937}} .warn{{background:#fef3c7;padding:10px;border-radius:8px;margin-top:16px}}
.small{{color:#6b7280;font-size:12px;margin-top:18px}}
</style></head><body>
<h1>Коммерческое предложение {html.escape(offer_no)}</h1>
<div class="muted">{html.escape(COMPANY['name'])} · {html.escape(COMPANY['tagline'])} · {html.escape(offer_date)}</div>
<p><b>Клиент:</b> {html.escape(client)}<br>
<b>Объект:</b> {html.escape(est.request.address or '—')}<br>
<b>Тип работ:</b> {html.escape(est.request.work_type)} · <b>Площадь:</b> {est.request.area_m2 or '—'} м² · <b>Срочность:</b> {'да' if est.request.urgency else 'нет'}</p>
<table><thead><tr><th>Работа</th><th style="text-align:right">Кол-во</th><th>Ед.</th><th style="text-align:right">Цена, ₽</th><th style="text-align:right">Сумма, ₽</th></tr></thead>
<tbody>{rows}</tbody>
<tfoot>
<tr class="tot"><td colspan="4">Итого без НДС</td><td style="text-align:right">{_fmt(est.subtotal)} ₽</td></tr>
<tr><td colspan="4">НДС {int(est.vat_rate*100)}%</td><td style="text-align:right">{_fmt(est.vat)} ₽</td></tr>
<tr class="tot"><td colspan="4">ИТОГО с НДС</td><td style="text-align:right">{_fmt(est.total_with_vat)} ₽</td></tr>
</tfoot></table>
{clar}
<p class="small">{html.escape(est.disclaimer)}<br>Срок действия предложения: до {html.escape(valid_until)}.<br>Контакты: {html.escape(COMPANY['phone'])} · {html.escape(COMPANY['email'])}</p>
</body></html>"""


def to_dict(est: Estimate) -> dict:
    return {
        "request": asdict(est.request),
        "lines": [asdict(l) for l in est.lines],
        "subtotal": est.subtotal,
        "min_order_adjustment": est.min_order_adjustment,
        "vat_rate": est.vat_rate,
        "vat": est.vat,
        "total_with_vat": est.total_with_vat,
        "total": est.total,
        "currency": est.currency,
        "disclaimer": est.disclaimer,
    }


def process(text: str, client: str = "Заказчик", offer_no: str = "FO-001",
            offer_date: Optional[str] = None) -> dict:
    req = parse_request(text)
    est = calculate_estimate(req)
    return {
        "estimate": to_dict(est),
        "offer_text": offer_text(est, client, offer_no, offer_date),
        "offer_html": offer_html(est, client, offer_no, offer_date),
    }
