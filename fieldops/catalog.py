# -*- coding: utf-8 -*-
"""Прайс-лист (плановые допущения) и справочники FieldOps."""
from __future__ import annotations

# Плановые ориентиры по открытым данным 2026 г. (см. docs/MARKET_RESEARCH.md).
# Это НЕ коммерческая оферта; перед продажей подставляются прайсы компании.
PRICE_BOOK_RUB = {
    "inspection": {"name": "Обследование кровли с цифровым отчётом", "unit": "усл.", "price": 12000.0},
    "demolition": {"name": "Демонтаж старого кровельного ковра", "unit": "м²", "price": 350.0},
    "repair_1_layer": {"name": "Локальный ремонт: 1 слой наплавляемого ковра", "unit": "м²", "price": 750.0},
    "repair_2_layers": {"name": "Ремонт: 2 слоя наплавляемого ковра с частичным вскрытием", "unit": "м²", "price": 950.0},
    "replacement": {"name": "Полная замена: 2 слоя с подготовкой основания", "unit": "м²", "price": 1100.0},
    "flashing": {"name": "Ремонт/восстановление примыканий", "unit": "м.п.", "price": 650.0},
    "drain_cleaning": {"name": "Очистка/ремонт водосточной воронки", "unit": "шт.", "price": 2500.0},
    "urgency": {"name": "Срочный выезд (в течение 24 ч)", "unit": "усл.", "price": 5000.0},
}

COMPANY = {
    "name": "CONVERGENTA FieldOps",
    "tagline": "AI-автоматизация заявок и коммерческих предложений",
    "phone": "+7 (___) ___-__-__",
    "email": "hello@convergenta.example",
}

VAT_RATE = 0.22
MIN_ORDER_RUB = 15000.0
OFFER_VALIDITY_DAYS = 14
