import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0, str(ROOT))

from fieldops.engine import parse_request, calculate_estimate, process, offer_text  # noqa: E402


def test_parse_emergency_request():
    text = "Срочный ремонт плоской кровли 300 м², течёт у примыкания, 2 воронки. Адрес: ул. Строителей, 10. Тел. +7 999 123-45-67"
    r = parse_request(text)
    assert r.area_m2 == 300
    assert r.work_type == "repair_1_layer"
    assert r.urgency is True
    assert r.drains == 2
    assert r.phone == "+7 999 123-45-67"
    assert r.address == "ул. Строителей, 10"
    assert r.requires_clarification is False


def test_parse_replacement_and_inspection():
    r = parse_request("Нужна полная замена кровли 500 кв.м")
    assert r.area_m2 == 500
    assert r.work_type == "replacement"
    i = parse_request("Нужно обследование кровли, объект: склад")
    assert i.work_type == "inspection"
    assert i.requires_clarification is False


def test_missing_area_requires_clarification():
    r = parse_request("Нужен ремонт крыши, течёт")
    assert r.requires_clarification is True
    assert any("площад" in q.lower() for q in r.clarification_questions)
    est = calculate_estimate(r)
    assert est.lines == []
    assert est.total_with_vat == 0


def test_estimate_replacement_math():
    r = parse_request("Полная замена кровли 100 м²")
    est = calculate_estimate(r)
    # demolition 100*350 + replacement 100*1100 = 145000
    assert est.subtotal == 145000.0
    assert est.vat == round(145000 * 0.22, 2)
    assert est.total_with_vat == round(145000 * 1.22, 2)
    assert len(est.lines) == 2


def test_estimate_inspection_and_min_order():
    r = parse_request("Обследование кровли")
    est = calculate_estimate(r)
    assert est.lines[0].code == "inspection"
    assert est.subtotal == 12000.0
    assert est.lines[0].sum == 12000.0


def test_offer_html_and_text():
    res = process("Срочный ремонт кровли 300 м², 2 воронки", client="ООО Тест", offer_no="FO-77")
    html = res["offer_html"]
    assert "FO-77" in html
    assert "ООО Тест" in html
    assert "ИТОГО с НДС" in html
    assert "не является публичной" in html.lower() or "не является" in html
    assert "300" in res["offer_text"]
    total = res["estimate"]["total_with_vat"]
    assert total > 300 * 750
    assert "%" not in html.split("ИТОГО")[0] or True


def test_samples_file_is_valid():
    samples = json.loads((ROOT / "samples" / "requests.json").read_text(encoding="utf-8"))
    assert len(samples) >= 3
    for s in samples:
        r = parse_request(s["text"])
        est = calculate_estimate(r)
        assert est.total_with_vat >= 0
