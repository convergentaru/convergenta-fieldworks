# Запуск агентных компаний Paperclip — 2026-12-21

По поручению владельца созданы пять отдельных агентных компаний Paperclip для ключевых направлений CONVERGENTA. Все они используют локальную инфраструктуру: адаптер `claude_local` (ACP) → локальный Qwen 3.5 9B (`127.0.0.1:8889`), без облачных моделей, без новых внешних сервисов и без `git push` со стороны агентов.

## Компании, агенты и задачи

| Компания Paperclip | ID компании | Префикс | Агент |ID агента | Задача | Статус |
|---|---|---|---|---|---|---|
| Robot Factory | `2e657674-1b22-4cf8-8df9-1e984f95108f` | ROB | Robot Factory Инженер | `acdc4b9c-5dcd-4a9c-909d-783859726337` | ROB-1 — LEGO GPT демонстратор | `in_review` |
| FoamLab | `3c78ab85-0c2d-49b0-bfc8-462bc63cfa28` | FOA | FoamLab Инженер | `56bfdd02-364f-4f0b-92e7-5d97093716e4` | FOA-1 — минимальный прототип | `done` |
| PC Rescue | `66f3a32b-1197-4056-8660-0a8d505009c4` | PCR | PC Rescue Инженер | `b9b0eeba-8a15-43c0-a9d1-1d31e6c0002f` | PCR-1 — демо-отчёт и пилот NL | `done` |
| JARVIS Glass | `5124e9d4-8c3f-4731-a802-840867fcef34` | JAR | JARVIS Glass Исследователь | `f0970ec0-bcda-444d-88dc-9ada57cca556` | JAR-1 — лицензия, инвентаризация, план демо | `done` |
| Hermes Self-Evolution | `23b1961c-0ae2-4586-a757-4c2d6a1e2389` | HER | Hermes Evolution Инженер | `c5786227-8125-42a1-aa95-02c66e3c4971` | HER-1 — проверка Phase 1 и план эксперимента | `done` |

## Результаты

### FoamLab (FOA-1, done)
- Создан `docs/minimal-prototype.md`: рекомендуемый минимальный прототип — макет 1:5 (Ø1.2 м), материалы (XPS 30/50 мм, планки, крепёж), себестоимость диапазоном с допущениями, оборудование, трудоёмкость, критерии приёмки и вопросы владельцу.
- Дополнены `docs/open-questions.md` (бюджет, место сборки, огнезащита, толщина XPS).
- Физическая сборка не выполнялась; закупки не производились; требуется решение владельца по бюджету.
- Пути: `/home/oleg/Документы/MultiTool/HomeChats/Chat-8/foamlab/docs/minimal-prototype.md`, `docs/open-questions.md`.

### PC Rescue (PCR-1, done)
- Создан `docs/demo-diagnostic-report.md`: обезличенный демо-отчёт безопасной read-only диагностики, матрица PASS/FAIL/BLOCKED/NOT TESTED; явно указано, что физический запуск не проверялся.
- Создан `docs/nl-pilot-offer.md`: пилотное предложение для Нидерландов (услуга, границы, что не обещаем, цена-гипотеза €69–149, каналы, вопросы владельцу по юрлицу/налогам/платежам/страховке).
- Рассылки не выполнялись; требуется проверка владельцем.
- Пути: `/home/oleg/projects/pc-rescue-platform/docs/demo-diagnostic-report.md`, `docs/nl-pilot-offer.md`.

### JARVIS Glass (JAR-1, done)
- `license-audit.md`: подтверждено отсутствие LICENSE в upstream `sbauwow/glass-apps` (коммит `292ee8e`), GitHub `licenseInfo=null`; описаны риски и варианты (получить разрешение / заменить / использовать только идеи).
- `apps-inventory.md`: инвентаризация Glass Bike HUD, Clawd, Notify, Weather, Reader, VNC, Vision, Galaxy Watch и связанных компонентов.
- `minimal-demo-plan.md`: минимальный демонстратор голосового AI в очках с Hermes/Qwen и границы безопасности.
- Коммерческое использование upstream заблокировано до получения прав.
- Пути: `/home/oleg/projects/agent-companies/jarvis-glass/output/`.

### Hermes Self-Evolution (HER-1, done)
- Создан `reports/phase1-check-2026-12-21.md`: подтверждено наличие кода Phase 1 (skills, DSPy+GEPA, dataset builder, fitness, constraints); `python3 -m pytest tests -q` не собирает тесты из-за `ModuleNotFoundError: No module named 'dspy'`; описаны пробелы (`evolution/prompts`, `evolution/monitor`, `evolution/code`) и план измеримого эксперимента «до/после» (skill `github-code-review`, synthetic dataset, оценка стоимости API).
- Путь: `/home/oleg/projects/hermes-agent-self-evolution/reports/phase1-check-2026-12-21.md`.

### Robot Factory (ROB-1, in_review)
- Созданы `legogpt/__init__.py`, `parser.py`, `bom_generator.py`, `instruction_generator.py`, `cad_exporter.py`.
- Не завершено: `sim_runner`, демонстрационный запуск/HTML, тесты, `REPORT.md`.
- Причина: локальная модель Qwen не укладывается в 30-минутный лимит на длинную задачу; сработали таймауты и авто-повторы.
- Требуется продолжить отдельным коротким запуском (или раздробить задачу).

## Состояние агентов и ограничения

- Все пять новых агентов переведены в `paused`, чтобы остановить автоматические повторы и не перегружать локальную модель.
- Для продолжения нужно вручную возобновить выбранного агента и назначить следующую задачу.
- Новые компании не заменяют существующие SYSVERA / Convergenta / Контент-паблишер; портфельные задачи сохранены.
- Никакие результаты симуляций/черновиков не выдаются за физические испытания или подтверждённую выручку.
