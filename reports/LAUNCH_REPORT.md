# LAUNCH REPORT — запуск CONVERGENTA (итоговый отчёт)

**Дата:** 2026-12-21  
**Исполнитель:** сессия MultiTool (портфельная работа, инженерия, коммерческие материалы)  
**Статус:** запуск выполнен в пределах доступных инструментов; ограничения указаны честно.

---

## 1. Что найдено

- **GitHub `convergentaru`**: 93 публичных репозитория, включая все 18 из задания;
  собственных продуктовых репозиториев мало, большинство — форки open-source проектов.
- **Локальная среда**: MultiTool, Paperclip (v2026.1214.0, компания Convergenta, 1 задача),
  локальная Qwen API (порт 8889), embeddings (8891), RAG HTTP (8897), Obsidian-vault
  (`robot-factory-os`), OpenSCAD 2021.01, Node 24, Python 3.14. **Bitrix24 не найден.**
- **Локальный Robot Factory** `/home/oleg/robot-factory-os`: не был на GitHub; содержит
  рабочие симуляции EXP-001/002 (PASS), CAD Rover 001, 22 теста.
- **Материалы владельца по трициклу и пенопластовому иглу** не найдены ни локально, ни на
  GitHub — эти направления созданы с нуля (честно отмечено).
- **CraftRuv**: три форка; лучший — `CraftRuv-na-komp` (React/TS + Node, 99 исходников);
  `CraftRuv` повреждён (бесконечная вложенность, 363 МБ); `CraftRuv-final` — референс.
- **VIRKA/RoofBot**: `RoofBot` — инвестпакет ООО «БКК» (СПб, ИНН 3906182387, запрос
  80–150 млн ₽), кода нет; `virka-rf` — исследования (материал/переработка, рынки,
  патенты, стратегия), кода нет. Общий бренд, разные блоки — объединены без слияния
  репозиториев.
- **Инженерные активы**: `MeArm`, `hoverboard-firmware-hack-FOC-bbcar`, `PLFM_RADAR`,
  `ros2-ev3dev`, `curiosity_ev3`, `ros2-ai-robot-guide-ru`, `OpenSCAD-MCP-Server` — форки
  без собственных доработок, пригодны как референсы, не как готовые продукты.
- **Диск занят на 96%** (свободно ~8.9 ГБ), ограничивает клоны/сборки.

## 2. Что уже существовало (не создано заново)

- Приложение CraftRuv-na-komp и два других CraftRuv.
- Инвестиционно-исследовательские материалы VIRKA (`RoofBot`, `virka-rf`) и публичный сайт
  https://convergentaru.github.io/virka-rf/ .
- Локальный Robot Factory (симуляции, CAD, тесты).
- Paperclip: компания Convergenta, задача CON-1 «Глава 5 — Как оценить бизнес-идею?».
- Инфраструктура Obsidian/RAG/Hermes/локальная модель — не менялась.

## 3. Что создано

### Документы портфеля (`convergenta-fieldworks/docs/`)

- `PORTFOLIO_AUDIT.md` — аудит среды и активов;
- `CONVERGENTA_VISION.md` — концепция, принципы, архитектура;
- `PROJECT_PORTFOLIO.md` — 7 направлений, фактический статус;
- `PROJECT_PRIORITY_MATRIX.md` — скоринг и уровни A/B/C;
- `BUSINESS_MODELS.md` — бизнес-модели и экономика;
- `MARKET_RESEARCH.md` — рынки РФ/NL/EU, конкуренты, цены, сертификация (источники 2026);
- `EXECUTION_ROADMAP.md` — план 7/30/90 дней;
- `OPEN_QUESTIONS.md`, `DECISIONS.md`.

### Демонстраторы (реальный код/модели, не только тексты)

| Направление | Демонстратор | Состояние | Тесты |
|---|---|---|---|
| FieldOps | Python-сервис (HTTP+SQLite): заявка → расчёт → КП, лендинг с калькулятором | **работающий** | 10 PASS |
| CraftRuv Studio | `engine.js` + UI: 3D SVG, детали, листы, стоимость, КП, CSV/JSON | **работающий** | 6 PASS |
| VIRKA Inspection | `report.html`: карта дефектов, фильтры, KPI, печать/PDF, JSON | **работающий** | 3 PASS |
| FoamLab | геодезический купол Ø6 м: OpenSCAD STL/PNG, SVG сборки/раскроя, BOM | **CAD/расчёт** | 4 PASS |
| TrikeLab | OpenSCAD трицикл STL/PNG + расчёт устойчивости | **CAD/расчёт** | 4 PASS |
| Workshop Electronics | Roof Health Sensor: ESP32-прошивка (референс), симулятор, схема, BOM | **прошивка/симуляция** | 6 PASS |
| Robot Factory | Rover 001: EXP-001/002 PASS, CAD OpenSCAD/LDraw, веб-демо | **симуляция/CAD** | 22 PASS |

**Итого: 55 автотестов PASS.** Физических прототипов и подтверждённых продаж нет.

### Коммерческие материалы

- FieldOps: позиционирование, 3 пакета (15–70 тыс. ₽ + подписка), прайс, шаблон КП,
  скрипты продаж, сегменты, план первых пилотов на 30 дней, лендинг.
- CraftRuv: оффер для мебельных мастерских, 3 пакета, план пилотов.
- VIRKA Inspection: КП, тарифы, методика, план пилота, roadmap робота.
- FoamLab/TrikeLab/Workshop Electronics: BOM/сметы, ограничения, планы.

### Obsidian

Добавлены 8 заметок в `02-Projects/Convergenta/` (обзор запуска + 7 направлений) и строка
в `00-Company/Indexes/Индекс проектов.md`. Vault: `/home/oleg/robot-factory-os`.

### Paperclip

Создано **8 новых проектов** и **32 задачи** (CON-2…CON-33): 10 завершённых (созданные
артефакты) и 22 следующих шага. Задача CON-1 не трогалась. **Агенты не создавались**
(правило «не плодить агентов»; в компании Convergenta агентов нет).

Проекты: FieldOps, CRAFTRUV STUDIO, VIRKA ROBOTICS, FOAMLAB, TRIKELAB,
WORKSHOP ELECTRONICS, ROBOT FACTORY, CONVERGENTA Launch.

## 4. Какие репозитории появились / обновлены

### Новые (созданы и запушены)

| Репозиторий | URL | Содержимое |
|---|---|---|
| `convergenta-fieldworks` | https://github.com/convergentaru/convergenta-fieldworks | портфель, FieldOps, лендинг, коммерция, отчёт |
| `foamlab` | https://github.com/convergentaru/foamlab | OpenSCAD, BOM, PNG/SVG, документация |
| `trikelab` | https://github.com/convergentaru/trikelab | CAD, расчёт устойчивости, BOM, безопасность |
| `workshop-electronics` | https://github.com/convergentaru/workshop-electronics | Roof Health Sensor: прошивка, симулятор, BOM, схема |
| `robot-factory` | https://github.com/convergentaru/robot-factory | симулятор Rover 001, CAD, демо, 22 теста |

### Обновлены существующие (аддитивно, без переименований и смены приватности)

- `CraftRuv-na-komp`: добавлен `convergenta-studio/` — коммит `4470f2b`.
- `virka-rf`: добавлен `products/virka-inspection/` и ссылка в README — коммит `0b2bed6`.
- `RoofBot`, все форки, приватные репозитории — **не изменялись**.

## 5. Какие демонстраторы готовы (ссылки)

- Публичные:
  - FieldOps (лендинг + демо-расчёт): https://convergentaru.github.io/convergenta-fieldworks/
  - VIRKA Inspection (интерактивный отчёт): https://convergentaru.github.io/virka-rf/products/virka-inspection/report.html
- Локально (рабочие файлы в `~/Документы/MultiTool/HomeChats/Chat-8/`):
  - FieldOps: `convergenta-fieldworks/fieldops/server.py` → http://127.0.0.1:8099/
  - CraftRuv Studio: `craftruv-studio-demo/index.html` (и в `CraftRuv-na-komp/convergenta-studio/`)
  - Robot Factory: `robot-factory/demo/index.html`
  - FoamLab: `foamlab/exports/geodesic_igloo.stl` + PNG/SVG/BOM
  - TrikeLab: `trikelab/exports/cargo_trike.stl` + PNG + `stability.md`
  - Workshop Electronics: `workshop-electronics/exports/block_diagram.svg`, `bom.json`, `demo_payloads.json`

## 6. Какие задачи созданы

- 8 проектов и 32 задачи в Paperclip, компания **Convergenta** (http://127.0.0.1:3100/boards).
- Завершённые (10): результаты этой сессии по каждому направлению.
- Открытые (22): продажи/пилоты (FieldOps, CraftRuv, VIRKA), КП поставщиков (FoamLab,
  TrikeLab, Workshop Electronics), инвентаризация/EXP-003 (Robot Factory), ответы владельца,
  недельный цикл продаж.
- 8 заметок и обновлённый индекс в Obsidian.

## 7. Что требует участия владельца

1. **Продажи/контакты**: звонки и сообщения от своего имени (10 касаний FieldOps, 5 CraftRuv).
2. **Партнёрство ООО «БКК» / бренд «Вирка.РФ»** для VIRKA Inspection (согласие, кто выезжает,
   права на РИД).
3. **Ответы на `OPEN_QUESTIONS.md`**: приоритеты, бюджет (ориентир до 50 тыс. ₽), домены/почта,
   лицензии, оборудование Robot Factory, удаление пустого `veseliy-poni`.
4. **Решения по расходам**: стенд Roof Health Sensor (~9,5 тыс. ₽), макет FoamLab 1:5
   (15–30 тыс. ₽), любые закупки для TrikeLab — **только после согласования**.
5. **Доступ/допуск для работы на высоте** при пилотах обследования кровель.

## 8. Где первые коммерческие возможности

1. **FieldOps** — кровельные/ремонтные компании: пакет «Старт» 15–25 тыс. ₽, «Пилот»
   40–70 тыс. ₽, сопровождение 8–15 тыс. ₽/мес; цикл 1–3 недели.
2. **VIRKA Inspection** — обследование плоской кровли с цифровым отчётом: 15–50 тыс. ₽ за
   объект (или подписка); цикл 2–4 недели; вход через партнёра-кровельщика.
3. **CraftRuv Studio** — мебельные мастерские: внедрение 15–70 тыс. ₽, подписка 5–10 тыс. ₽/мес.
4. Дополнительно: Roof Health Sensor как допродажа к VIRKA (после испытаний); FoamLab —
   EVENT-конструкции; Robot Factory — учебные наборы/демонстрации.

Это гипотезы для проверки, не подтверждённая выручка.

## 9. Три приоритетных направления

1. **CONVERGENTA AI / FIELDOPS** — максимум ресурсов, первые платные пилоты.
2. **VIRKA INSPECTION** — существующая отраслевая экспертиза и бренд; услуга до робота.
3. **CRAFTRUV STUDIO** — самая зрелая кодовая база + готовый демонстратор; пилоты у мастерских.

Остальные (FoamLab, Workshop Electronics, Robot Factory — уровень B; TrikeLab и
VIRKA Robotics — уровень C) не закрыты: для них созданы репозитории, документы, планы и
задачи в Paperclip.

## 10. Что будет сделано в следующие семь дней (21–27.12.2026)

| День | Действие | Результат |
|---|---|---|
| 1 (сделано) | Аудит, портфель, репозитории, демо, Paperclip, Obsidian | этот отчёт |
| 2 | FieldOps: 30 лидов, проверить 5, подготовить 3 сообщения | таблица лидов |
| 3 | FieldOps: 10 касаний, 2 демо | 2 диалога |
| 4 | CraftRuv: 5 касаний мастерским, запрос прайсов | 1–2 демо |
| 5 | VIRKA: согласование с ООО «БКК»/владельцем | решение по пилоту |
| 6 | Robot Factory/электроника: инвентаризация, решение по стендам | чек-лист/решение |
| 7 | Итоги недели, обновление Paperclip/Obsidian | план следующей недели |

**Критерий недели:** 10+ касаний, 2 демонстрации, 1 согласованный пилот (или зафиксированные
блокеры с понятным следующим шагом).

---

## Проверка и ограничения

- Все тесты прогнаны 2026-12-21: **55 PASS** (FieldOps 10, CraftRuv 6, VIRKA 3, FoamLab 4,
  TrikeLab 4, Workshop Electronics 6, Robot Factory 22).
- GitHub Pages: лендинг FieldOps и отчёт VIRKA возвращают HTTP 200.
- Демонстраторы проверены в браузере (CraftRuv: 5 строк спецификации + SVG + КП; VIRKA:
  8 маркеров, 8 строк таблицы, диапазон 265 000–530 000 ₽; FieldOps API: health ok,
  заявка сохранена, сумма 286 700 ₽ с НДС).
- **Не сделано / ограничения:** физические прототипы не собирались; клиенты и продажи не
  подтверждены; Bitrix24 отсутствует; материалы ООО «БКК» не публиковались; права на
  «Вирка.РФ»/РИД не пересматривались; партнёрство и закупки — за владельцем; на диске
  свободно ~8.9 ГБ.
