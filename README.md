# CONVERGENTA FIELDWORKS

Технологическая мастерская CONVERGENTA: AI-автоматизация, цифровое производство,
робототехника, электроника, инженерные конструкции и новые физические продукты.

Этот репозиторий — «штаб» портфеля: концепция, аудит активов, приоритеты, бизнес-модели,
рынки, дорожная карта, коммерческие материалы и работающий демонстратор **FieldOps**.

## Состояние на 2026-12-21

| Направление | Демонстратор | Репозиторий |
|---|---|---|
| CONVERGENTA AI / FIELDOPS | сервис «заявка → расчёт → КП» + лендинг | этот репозиторий (`fieldops/`, `landing/`) |
| CRAFTRUV STUDIO | параметрический конфигуратор мебели | `CraftRuv-na-komp/convergenta-studio/` |
| VIRKA ROBOTICS | интерактивный отчёт обследования кровли | `virka-rf/products/virka-inspection/` |
| FOAMLAB | геодезический купол Ø6 м: CAD, BOM | `foamlab` |
| TRIKELAB | CAD грузового трицикла + расчёт устойчивости | `trikelab` |
| WORKSHOP ELECTRONICS | Roof Health Sensor: архитектура, прошивка, симулятор | `workshop-electronics` |
| ROBOT FACTORY | симулятор Rover 001, CAD, демо, 22 теста | `robot-factory` |

## Документы портфеля

- [PORTFOLIO_AUDIT.md](docs/PORTFOLIO_AUDIT.md) — аудит среды и всех активов
- [CONVERGENTA_VISION.md](docs/CONVERGENTA_VISION.md) — концепция и архитектура
- [PROJECT_PORTFOLIO.md](docs/PROJECT_PORTFOLIO.md) — портфель и фактический статус
- [PROJECT_PRIORITY_MATRIX.md](docs/PROJECT_PRIORITY_MATRIX.md) — приоритеты A/B/C
- [BUSINESS_MODELS.md](docs/BUSINESS_MODELS.md) — бизнес-модели
- [MARKET_RESEARCH.md](docs/MARKET_RESEARCH.md) — рынки NL/EU/РФ, конкуренты, цены
- [EXECUTION_ROADMAP.md](docs/EXECUTION_ROADMAP.md) — план 7/30/90 дней
- [OPEN_QUESTIONS.md](docs/OPEN_QUESTIONS.md) · [DECISIONS.md](docs/DECISIONS.md)
- [Результаты агентных компаний](docs/agent-companies/README.md) · [Расследование идей (CON-48)](docs/IDEAS-INVESTIGATION-2026-12-21.md)
- [LAUNCH_REPORT.md](reports/LAUNCH_REPORT.md) — итоговый отчёт о запуске

## FieldOps — быстрый старт

```bash
python3 -m pytest fieldops/tests -q        # 10 тестов
python3 -m fieldops.server --port 8099     # http://127.0.0.1:8099/
python3 -m fieldops.cli \
  --text "Срочный ремонт плоской кровли 300 м², 2 воронки" \
  --client "ООО Кровля-Сервис"
```

Подробнее: [fieldops/README.md](fieldops/README.md).

## Коммерческие материалы

- [Позиционирование](commercial/positioning.md)
- [Три пакета](commercial/packages.md)
- [Прайс-лист](commercial/price-list.md)
- [Шаблон КП](commercial/offer-template.md)
- [Скрипты продаж](commercial/sales-scripts.md)
- [План первых пилотов](commercial/pilot-plan.md)
- [Целевые сегменты](commercial/target-segments.md)
- Лендинг: [landing/index.html](landing/index.html)

## Принципы

Сначала продукты, клиенты и первые продажи — потом платформа и юридические лица.
Все документы разделяют подтверждённые факты, допущения и гипотезы. Цены и демо-данные
помечены как предварительные и не являются публичной офертой.

## Лицензия

Код — MIT (см. [LICENSE](LICENSE)); документы — CC BY 4.0, если не указано иное.
Материалы ООО «БКК» и коммерчески чувствительные данные не публикуются здесь.
