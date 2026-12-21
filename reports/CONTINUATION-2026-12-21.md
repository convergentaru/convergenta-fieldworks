# Продолжение запуска CONVERGENTA — что остановилось и что доделано

**Дата:** 2026-12-21 (вечер)  
**Контекст:** после первого запуска портфеля (см. `LAUNCH_REPORT.md`) была запущена вторая
волна — агентные компании Paperclip и единый план направлений A–I
(`docs/AGENT-COMPANIES-LAUNCH-2026-12-21.md` в этом репозитории). Работа остановилась на
закрытии агентных задач и переносе результатов в GitHub/Paperclip.

---

## 1. На каком моменте остановилось

- Созданы и отработали 5 агентных компаний Paperclip: Robot Factory (`ROB-1`), FoamLab
  (`FOA-1`), PC Rescue (`PCR-1`), JARVIS Glass (`JAR-1`), Hermes Self-Evolution (`HER-1`).
  Все пять задач закрыты, агенты переведены в `paused`.
- **LEGO GPT** доведён до конца: `legogpt/` (parser, BOM, инструкции, CAD/LDraw, sim_runner,
  demo, 3 примера, тесты, demo_output), коммит `14de539` в `convergentaru/robot-factory`.
- FoamLab: `docs/minimal-prototype.md` (коммит `15f95ba`).
- Hermes: отчёт `reports/phase1-check-2026-12-21.md` (коммит `6142d30`).
- PC Rescue: документы `docs/demo-diagnostic-report.md` и `docs/nl-pilot-offer.md` были
  созданы, но лежали незакоммиченными.
- JARVIS Glass: `license-audit.md`, `apps-inventory.md`, `minimal-demo-plan.md` были только
  локально (`/home/oleg/projects/agent-companies/jarvis-glass/output/`).
- Остановились на «хвостах»: дублирующие задачи компании Convergenta (CON-34…CON-39, CON-43,
  CON-46, CON-48) оставались `todo`; TrikeLab CAD всё ещё был в исходной компоновке v1;
  README Robot Factory не упоминал LEGO GPT; не было расследования идей (CON-48);
  приёмник телеметрии Roof Health Sensor не был реализован.

## 2. Что доделано сейчас

| Что | Результат | Ссылка / коммит |
|---|---|---|
| **LEGO GPT** | Проверены 8 тестов LEGO GPT и 30 тестов в репозитории (`tests + legogpt/tests`); демо `rover001` воспроизводит PASS (симуляция, `physical_test_performed=False`). README и ROADMAP дополнены разделом LEGO GPT. | `robot-factory` → коммит `942e89c`; https://github.com/convergentaru/robot-factory/tree/main/legogpt |
| **TrikeLab CAD v2** | CAD переведён на улучшенную компоновку: колея 900 мм, база 1900 мм, сиденье 700 мм, платформа 1000×700 мм. STL и 4 рендера перегенерированы, docs/spec.md и docs/demo.md обновлены, добавлен тест параметров SCAD. 5 тестов PASS. | `trikelab` → `705963d` |
| **Roof Health Sensor → VIRKA** | Добавлен MVP-приёмник телеметрии (Python stdlib, HTTP + SQLite), валидация схемы `roof-health-sensor/v1`, история, сводка и демо-дашборд `/`. 10 тестов PASS (4 новых). | `workshop-electronics` → `5d3a199` |
| **JARVIS Glass** | Копии трёх документов опубликованы в штабном репозитории: `docs/glass-apps/` и дубль `docs/agent-companies/jarvis-glass/`; ссылки добавлены в `docs/agent-companies/README.md`. Оригинальный коммит JAR-1 — `ab9892d`. | `convergenta-fieldworks` |
| **PC Rescue** | Документы закоммичены в приватный репозиторий отдельной веткой: `docs/agent-companies-2026-12-21`, коммит `1de6be9`; рабочая ветка возвращена на `research/troubleshooting-knowledge-20261028`. | `pc-rescue-platform` (private) |
| **AI Center (CON-46)** | Решение зафиксировано: локальная заготовка `ai-control-center` архивируется без удаления; актуальная документация — Obsidian `01-Strategy/AI-Center.md` и `09-Decisions/ADR-105-AI-Center.md`. | Obsidian |
| **CON-48 (идеи)** | Создан отчёт расследования: содержательные первоисточники не найдены, только однострочные упоминания в `robot-factory-os/docs/06-ideas.md` (строки 27–29) и вторичные ссылки. Вопрос владельцу зафиксирован. | `convergenta-fieldworks/docs/IDEAS-INVESTIGATION-2026-12-21.md` |
| **Paperclip** | Закрыты (done) с комментариями и ссылками: `CON-20`, `CON-34`, `CON-35`, `CON-36`, `CON-37`, `CON-38`, `CON-39`, `CON-43`, `CON-46`, `CON-48`. По `CON-25` добавлен комментарий о частичном прогрессе (HTTP-приёмник готов; калибровка ждёт образцов). | http://127.0.0.1:3100/ (компания Convergenta) |
| **Obsidian** | Статусы синхронизированы (`paperclip_sync.py sync`: 11 компаний, 29 проектов, 81 задача, 19 агентов, 107 файлов, ошибок нет). Дополнены open questions. | `/home/oleg/robot-factory-os` |
| **Портфель** | Обновлены `docs/PROJECT_PORTFOLIO.md` (LEGO GPT, приёмник телеметрии, TrikeLab v2, 68 тестов), `docs/AGENT-COMPANIES-LAUNCH-2026-12-21.md`, `docs/OPEN_QUESTIONS.md`. | `convergenta-fieldworks` → `ce96b51`, `a21361d` |

## 3. Проверка (2026-12-21)

| Репозиторий | Команда | Результат |
|---|---|---|
| `convergenta-fieldworks` | `python3 -m pytest fieldops/tests -q` | 10 passed |
| `CraftRuv-na-komp/convergenta-studio` | `node --test tests/engine.test.js` | 6 passed |
| `virka-rf/products/virka-inspection` | `python3 -m pytest tests -q` | 3 passed |
| `foamlab` | `python3 -m pytest tests -q` | 4 passed |
| `trikelab` | `python3 -m pytest tests -q` | 5 passed |
| `workshop-electronics` | `python3 -m pytest tests -q` | 10 passed |
| `robot-factory` | `python3 -m pytest tests legogpt/tests -q` | 30 passed |
| **Итого** | | **68 passed** |

- GitHub Pages: лендинг FieldOps — https://convergentaru.github.io/convergenta-fieldworks/ (200);
  отчёт VIRKA — https://convergentaru.github.io/virka-rf/products/virka-inspection/report.html (200).
- `physical_test_performed: false` во всех симуляциях; физические прототипы не собирались.

## 4. Что осталось

### 4.1. Требует действий владельца (без них не двигается)

- **FieldOps (CON-2…CON-4):** собрать 30 лидов, провести 10 касаний, 2 демо, подписать
  первый пилот; дать реальные контакты/отправить сообщения от своего имени.
- **CraftRuv (CON-8, CON-9):** получить прайсы 2 мастерских, 5 касаний, 1 пилот.
- **VIRKA Inspection (CON-12, CON-13):** согласовать с ООО «БКК»/владельцем бренд и пилот,
  определить, кто выполняет выезд (допуск по работе на высоте).
- **FoamLab (CON-16…CON-18):** запросить КП на XPS/планки, утвердить бюджет макета 1:5
  (ориентир 15–40 тыс. ₽) и место сборки, проверка пожарных требований/прочности специалистом.
- **TrikeLab (CON-21, CON-22):** КП поставщиков, прочностной расчёт рамы, правовой статус
  и площадка для испытаний (закупки — только после согласования).
- **Workshop Electronics (CON-24, CON-25):** закупить компоненты стенда (~9,5 тыс. ₽),
  замерить потребление; калибровка зонда требует образцов кровли (нужны образцы).
- **Robot Factory (CON-27…CON-29):** инвентаризация LEGO/EV3/Arduino/LiDAR, решение о
  закупке, EXP-003 на стенде, физический Rover 001.
- **Общее (CON-32, CON-33, CON-1):** недельный цикл продаж, ответы на `OPEN_QUESTIONS.md`,
  Founder Academy (глава 5 — личное чтение/обсуждение).
- **Glass Apps:** запросить разрешение у автора `sbauwow/glass-apps` или заменить код —
  без этого коммерческое использование запрещено (CON-37 закрыт как аудит, но право не получено).
- **PC Rescue (NL):** юридические/налоговые/платёжные вопросы, бренд, страхование, рассылки;
  физический тест на тестовом ПК/образе (PCR-1 дал только документы).
- **GSM AI Operator («Ишка»):** доступ к телефону/GSM-линии и согласие на запись для
  реального входящего звонка (SYS-18).
- **Hermes Self-Evolution (CON-44, CON-45):** согласовать расход API (~$2–10) и установку
  `dspy` в отдельное окружение для эксперимента «до/после».
- **Content Publisher (CMPA-1…CMPA-5):** утвердить контент-план, каналы и публикации;
  задачи созданы без автозапуска, часть уже в `in_progress` у существующих агентов.

### 4.2. Можно сделать инженерно/исследовательски без внешних действий

- **CON-10:** интеграция `engine.js` CraftRuv в React-приложение и оптимизация раскроя
  (после решения приоритета).
- **CON-40…CON-42:** кабинетное исследование VIRKA Recycling (FTO-обзор, обзор технологий,
  экономическая рамка) — P3, требует аккуратности с юридическими выводами.
- **CON-47:** пилот внедрения AI в один проект CONVERGENTA с измерением результата.
- **CON-14:** VIRKA Robotics — этап 1 только после 2+ платных обследований (по плану).

## 5. Итог

Работа не «зависла» на недоделанном коде: все агентные задачи и LEGO GPT были завершены,
но остались организационные хвосты. Сейчас закрыты 10 задач Convergenta, синхронизированы
Paperclip и Obsidian, обновлены TrikeLab CAD, Roof Health Sensor (приёмник телеметрии),
README Robot Factory, сохранены документы JARVIS Glass и PC Rescue. Оставшиеся 27 задач
компании Convergenta и открытые задачи других компаний — это преимущественно продажи,
закупки, согласования и внешние доступы, то есть следующий шаг за владельцем.
