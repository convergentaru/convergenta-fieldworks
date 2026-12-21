# Инвентаризация приложений JARVIS Glass (upstream)

**Репозиторий:** https://github.com/sbauwow/glass-apps  
**Коммит:** 292ee8e (2026-09-15)  
**Дата инвентаризации:** 2026-12-21

> **Важно:** Все данные основаны на анализе локального клона. Функциональное тестирование не проводилось.

---

## Таблица приложений

| Приложение | Назначение | Исходники | APK | Требования | Статус проверки | Риски |
|------------|------------|-----------|-----|------------|-----------------|-------|
| **glass-bike-hud** | HUD для велоспорта: пульс, скорость, дистанция через BLE | ✅ `/glass-bike-hud/` (5205 строки README) | ✅ `apks/glass-bike-hud.apk` (24.6 KB) | Glass EE + **watch-bike-hud** на Galaxy Watch, BLE GATT | Частично | Зависит от часов, требует сопряжения |
| **glass-clawd** | Голосовой AI-чат с Claude (Whisper + Anthropic API) | ✅ `/glass-clawd/` (1977 строк README) | ✅ `apks/glass-clawd.apk` (33.2 KB) | Glass EE + Python-сервер (Whisper + API key) | Частично | Требуется внешний сервер, API ключи |
| **glass-notify-client** | Клиент для forwarding уведомлений с телефона | ✅ `/glass-notify/` | ✅ `apks/glass-notify-client.apk` (28.7 KB) | Wear OS/Galaxy Watch (не Glass!) | Частично | Требует телефон, не Glass-native |
| **glass-notify** | Forwarding уведомлений + GPS passthrough + tilt-to-wake | ✅ `/glass-notify/` (1825 строк README) | ✅ `apks/glass-notify.apk` (27.4 KB) | Glass EE + glass-notify-client на телефоне, mock location | Частично | Требует телефон, permissions для GPS passthrough |
| **glass-weather** | Погода: текущие условия и прогноз через Open-Meteo | ✅ `/glass-weather/` (1354 строки README) | ✅ `apks/glass-weather.apk` (35.2 KB) | Glass EE + GPS/network, Open-Meteo API | Частично | Зависит от сети, бесплатный API |
| **glass-reader** | PDF/EPUB читалка с teleprompter режимом | ✅ `/glass-reader/` | ✅ `apks/glass-reader.apk` (12.2 MB) | Glass EE + доступ к storage, PdfBox-Android | Частично | Большой размер APK, требует файлы на storage |
| **glass-vnc** | VNC viewer с 4 режимами зума | ✅ `/glass-vnc/` (2574 строки README) | ✅ `apks/glass-vnc.apk` (35.1 KB) | Glass EE + VNC сервер, INTERNET/WAKE_LOCK | Частично | Только просмотр, не управление |
| **glass-watch-input** | BLE bridge для ввода с часов (AccessibilityService) | ✅ `/glass-watch-input/` (8357 строк README) | ✅ `apks/glass-watch-input.apk` (35.2 KB) | Glass EE + **watch-input** на часах, root daemon | Частично | Требует root для D-pad injection |
| **watch-input** | Remote control с часов (Wear OS, Kotlin) | ✅ `/watch-input/` (1591 строка README) | ✅ `apks/watch-input.apk` (2.4 MB) | Wear OS/Galaxy Watch 4-7, BLE GATT server | Частично | Требует часы, большой размер APK |

---

## Детали по приложениям

### glass-bike-hud
| Параметр | Значение |
|----------|----------|
| **Назначение** | HUD для велоспорта: отображает пульс, скорость, дистанцию, время поездки |
| **Комплектация** | Требует companion app `watch-bike-hud` на Galaxy Watch |
| **Технологии** | Bluetooth LE GATT (notify characteristics), Android Java |
| **Permissions** | BLUETOOTH, BLUETOOTH_ADMIN, ACCESS_COARSE_LOCATION, WAKE_LOCK |
| **Исходники** | `/glass-bike-hud/` — Gradle проект, README 5205 строк |
| **APK** | `apks/glass-bike-hud.apk` (24.6 KB) |
| **Дата добавления** | 2026-02-15 (коммит 60a3647) |
| **Последние изменения** | Не найдено в истории после initial commit |

### glass-clawd
| Параметр | Значение |
|----------|----------|
| **Назначение** | Голосовой ассистент с Claude AI: запись → Whisper transcription → Claude response |
| **Комплектация** | Требует Python-сервер (Whisper + Anthropic API key) |
| **Технологии** | AudioRecord, HTTP server, faster-whisper, Anthropic SDK |
| **Permissions** | INTERNET, RECORD_AUDIO |
| **Исходники** | `/glass-clawd/` — Gradle проект + `server/` для Python-сервера |
| **APK** | `apks/glass-clawd.apk` (33.2 KB) |
| **Дата добавления** | 2026-02-14 коммит 53dd43e (замена Google Speech на Whisper) |

### glass-notify + glass-notify-client
| Параметр | Значение |
|----------|----------|
| **Назначение** | Forwarding уведомлений с телефона на Glass + GPS passthrough + tilt-to-wake |
| **Комплектация** | Требует `glass-notify-client` на телефоне (Wear OS) |
| **Технологии** | TCP port 9876, JSON protocol, Android LocationManager |
| **Permissions Glass** | INTERNET, WAKE_LOCK, ACCESS_WIFI_STATE, ACCESS_FINE_LOCATION, ACCESS_MOCK_LOCATION |
| **Исходники** | `/glass-notify/` — Gradle проект + test_notify.py |
| **APK** | `apks/glass-notify.apk` (27.4 KB), `apks/glass-notify-client.apk` (28.7 KB) |
| **Дата добавления** | 2026-02-15 коммит 2de089a |

### glass-weather
| Параметр | Значение |
|----------|----------|
| **Назначение** | Погода: текущая температура, условия, прогноз на час (Open-Meteo API) |
| **Комплектация** | Не требуется |
| **Технологии** | Open-Meteo API (no auth), геокодирование городов |
| **Permissions** | INTERNET, ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION, WAKE_LOCK |
| **Исходники** | `/glass-weather/` — Gradle проект |
| **APK** | `apks/glass-weather.apk` (35.2 KB) |
| **Дата добавления** | 2026-02-14 коммит a310daa |
| **Последние изменения** | 2026-02-15: city-based location via geocoding (коммит 4eb6571) |

### glass-reader
| Параметр | Значение |
|----------|----------|
| **Назначение** | PDF/EPUB читалка с book mode и teleprompter mode |
| **Комплектация** | Не требуется |
| **Технологии** | PdfBox-Android, EPUB parsing |
| **Permissions** | READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE |
| **Исходники** | `/glass-reader/` — Gradle проект |
| **APK** | `apks/glass-reader.apk` (12.2 MB) |
| **Дата добавления** | 2026-02-16 коммит 264e19e |
| **Последние изменения** | 2026-02-16: EPUB support (коммиты a5d533b, 968d3f6) |

### glass-vnc
| Параметр | Значение |
|----------|----------|
| **Назначение** | VNC remote desktop viewer с 4 режимами зума (full/quarter/half/zoom) |
| **Комплектация** | Не требуется |
| **Технологии** | RFB protocol, Zlib/Raw/CopyRect encodings |
| **Permissions** | INTERNET, WAKE_LOCK |
| **Исходники** | `/glass-vnc/` — Gradle проект (2574 строки README) |
| **APK** | `apks/glass-vnc.apk` (35.1 KB) |
| **Дата добавления** | 2026-02-14 коммит aeafbece |
| **Последние изменения** | 2026-02-14: Zlib encoding, viewport-only requests (коммит 5348146) |

### glass-watch-input
| Параметр | Значение |
|----------|----------|
| **Назначение** | BLE input bridge: получает события с часов, injects как system-wide key events |
| **Комплектация** | Требует `watch-input` на Galaxy Watch, root daemon для D-pad injection |
| **Технологии** | AccessibilityService, BLE GATT, root key bridge daemon (FIFO) |
| **Permissions** | BLUETOOTH, BLUETOOTH_ADMIN, ACCESS_COARSE_LOCATION |
| **Исходники** | `/glass-watch-input/` — Gradle проект + setup.sh |
| **APK** | `apks/glass-watch-input.apk` (35.2 KB) |
| **Дата добавления** | 2026-02-15 коммит a232d82 |
| **Последние изменения** | 2026-02-16: DPAD injection fix (коммит dd340ac), SetupActivity fix (коммит 9a583ba) |

### watch-input
| Параметр | Значение |
|----------|----------|
| **Назначение** | Wear OS remote control: D-pad, system buttons, rotary encoder → BLE GATT server |
| **Комплектация** | Требует `glass-watch-input` на Glass |
| **Технологии** | Wear OS Kotlin, BLE GATT server, foreground service |
| **Platform** | Wear OS (Galaxy Watch 4/5/6/7) |
| **Permissions** | BLUETOOTH_ADVERTISE, BLUETOOTH_CONNECT, FOREGROUND_SERVICE, WAKE_LOCK, POST_NOTIFICATIONS |
| **Исходники** | `/watch-input/` — Gradle проект (1591 строка README) |
| **APK** | `apks/watch-input.apk` (2.4 MB) |
| **Дата добавления** | 2026-02-15 коммит a232d82 |

---

## Примечания

### Отсутствующие приложения из запроса
Следующие приложения были упомянуты в задаче, но не найдены или не требуют детального анализа:
- `glass-vision` — папка существует (BRAINSTORM.md), но нет README и APK. **Не проверено** функциональное назначение.

### Общие замечания
1. **Лицензия:** Upstream не имеет LICENSE файла → коммерческое использование требует разрешения владельца
2. **Тестирование:** Функциональное тестирование на устройстве не проводилось
3. **Зависимости:** Многие приложения требуют companion apps (часы/телефон)
4. **Permissions:** Используется `ACCESS_MOCK_LOCATION` (glass-notify), `BLUETOOTH_ADMIN`, `RECORD_AUDIO` — требует внимания при porting

### Статус проверки для каждого приложения
| Приложение | Проверено |
|------------|-----------|
| glass-bike-hud | ⚠️ Только чтение исходников |
| glass-clawd | ⚠️ Только чтение исходников |
| glass-notify-client | ⚠️ Только чтение исходников |
| glass-notify | ⚠️ Только чтение исходников |
| glass-weather | ⚠️ Только чтение исходников |
| glass-reader | ⚠️ Только чтение исходников |
| glass-vnc | ⚠️ Только чтение исходников |
| glass-watch-input | ⚠️ Только чтение исходников |
| watch-input | ⚠️ Только чтение исходников |

---

*Документ подготовлен на основе анализа локального клона `/home/oleg/projects/glass-apps`.*  
*Источник данных: git history, README.md файлов, список APK в `apks/`*
