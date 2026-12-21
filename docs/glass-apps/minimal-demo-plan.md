# План минимального демонстратора голосового AI в очках

**Проект:** JARVIS Glass (внутренний)  
**Дата:** 2026-12-21  
**Статус:** Предварительный план

---

## Цель

Создать минимально рабочий демонстратор голосового AI-ассистента для Google Glass Explorer Edition с интеграцией локальных моделей (Hermes/Qwen) и чёткими границами безопасности.

---

## Архитектура

```
┌─────────────────────────────────────────────────────────────────┐
│                        Google Glass                              │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │                    glass-clawd (упрощённый)                │  │
│  │  ┌─────────────┐    ┌───────────────┐    ┌────────────┐   │  │
│  │  │ AudioRecord │→   │   HTTP POST   │→   │ Claude API │   │  │
│  │  │ 16kHz mono  │    │ /voice        │    │ (или local) │   │  │
│  │  └─────────────┘    └───────────────┘    └────────────┘   │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Linux Host (Python server)                 │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │                   whisper_local_server.py                  │  │
│  │  ┌─────────────┐    ┌───────────────┐    ┌────────────┐   │  │
│  │  │  Receive    │→   │ Whisper/Hermes │→   │ Generate  │   │  │
│  │  │ WAV audio   │    │ Qwen-7B local │    │ response   │   │  │
│  │  └─────────────┘    │ (Ollama)      │    └────────────┘   │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
```

---

## Компоненты

### 1. Glass app (glass-clawd-minimal)

**Файлы:** `/jarvis-glass/apps/glass-clawd-minual/`

| Функция | Описание |
|---------|----------|
| **Запись** | `AudioRecord` 16kHz, 16-bit, mono (CHINEL_16) |
| **Отправка** | HTTP POST multipart/form-data WAV файл на localhost:5000/voice |
| **Отображение** | Простой чат UI с транскрипцией и ответом |
| **Цикл** | Auto-restart после ответа для непрерывного диалога |

**Permissions:** `INTERNET`, `RECORD_AUDIO`

**Минимальный код (MainActivity.java):**
```java
// Запись → HTTP POST → display response
// Без сложных фич: только один endpoint /voice
```

### 2. Python server

**Файл:** `/jarvis-glass/server/whisper_local_server.py`

| Функция | Описание |
|---------|----------|
| **Endpoint** | `POST /voice` — multipart WAV → `{transcription, response}` |
| **Transcription** | Ollama + `qwen:7b` или local Hermes |
| **Generation** | Ollama + `llama3:8b` или Hermes |
| **Аутентификация** | None (localhost-only) |

**Минимальный код:**
```python
from fastapi import FastAPI, UploadFile
from ollama import chat
import wave
import io

app = FastAPI()

@app.post("/voice")
async def voice_transcribe(file: UploadFile):
    # Читаем WAV, конвертируем в PCM
    # Отправляем в Ollama qwen:7b для транскрипции
    # Генерируем ответ через llama3:8b или Hermes
    return {"transcription": "...", "response": "..."}
```

---

## Требования к окружению

### Glass Explorer Edition (AOSP 5.1.1)
- Android SDK API 19 / targetSdk 19
- Java 11, AGP 8.9.0
- `minSdk 19` — работает на EE без модификаций

### Linux Host
- Python 3.10+
- Ollama (локально) с моделями:
  - `qwen:7b` (или `hermes:latest`) — транскрипция
  - `llama3:8b` или `hermes:latest` — генерация ответов

**Команда запуска:**
```bash
ollama pull qwen:7b
ollama pull llama3:8b
python server/whisper_local_server.py
```

---

## Границы безопасности

| Область | Ограничение | Реализация |
|---------|-------------|------------|
| **Сеть** | Только localhost | Hardcoded IP в glass-clawd, нет внешних запросов |
| **API keys** | Нет внешних API | Полностью локальные модели (Ollama) |
| **Данные** | Локальная запись | WAV файл не сохраняется, только в памяти |
| **Permissions** | Минимальный набор | Только `INTERNET`, `RECORD_AUDIO` |
| **Контекст** | Session-only | Нет persistence между запусками |

### Что НЕ включено (намеренно)

- ❌ Запись на диск
- ❌ Cloud API (Anthropic, OpenAI)
- ❌ External network access
- ❌ Conversation history storage
- ❌ Voice command recognition (только POST)

---

## Критерии успешной демонстрации

| Критерий | Проверка |
|----------|----------|
| **Запись голоса** | Tap/camera button → слышен микрофон |
| **Транскрипция** | Голосовое сообщение транскрибируется в текст |
| **Ответ AI** | Получается осмысленный ответ от локальной модели |
| **Авто-цикл** | После ответа запись возобновляется |
| **Без внешних API** | Нет запросов к интернету (проверка `curl -I localhost:5000`) |

---

## План разработки

### Этап 1: Базовый стек (2 дня)

- [ ] Создать Gradle проект с `minSdk 19`, Java 11
- [ ] Реализовать `AudioRecord` → WAV в memory buffer
- [ ] HTTP POST multipart на localhost:5000/voice
- [ ] Display response в UI (TextView + ScrollView)

### Этап 2: Python server (3 дня)

- [ ] FastAPI endpoint `/voice`
- [ ] Ollama integration для транскрипции
- [ ] Ollama integration для генерации ответов
- [ ] Error handling (model not loaded, timeout)

### Этап 3: Интеграция и тесты (2 дня)

- [ ] End-to-end тест на Glass → Python → Glass
- [ ] Проверка безопасности (no external network)
- [ ] Документация (README с командой запуска)

---

## Риски и ограничения

| Риск | Вероятность | Мера снижения |
|------|-------------|---------------|
| **Ollama недоступен** | Низкая | Local models, проверка при запуске |
| **Маленький контекст Qwen-7B** | Средний | Session-only, нет history |
| **Слабый Glass CPU (Jaguar)** | Высокая | Минимальный код, no heavy processing на Glass |
| **Bluetooth interference** | Низкая | Только localhost, no BLE в этом демо |

---

## Сравнение с upstream glass-clawd

| Фича | Upstream | Minimal demo |
|------|----------|--------------|
| Transcription | faster-whisper + cloud | Ollama local Qwen |
| Generation | Anthropic API | Ollama local Llama3/Hermes |
| Network | External (Anthropic) | localhost-only |
| Audio format | WAV 16kHz/mono | WAV 16kHz/mono |
| UI complexity | Full chat + scroll | Simple TextView |

---

## Следующие шаги

1. Создать директорию `/jarvis-glass/apps/glass-clawd-minimal/`
2. Создать базовый Gradle проект (copy из glass-clawd)
3. Упростить MainActivity до одного endpoint /voice
4. Настроить Python server с Ollama
5. Протестировать end-to-end

---

*Документ подготовлен на основе анализа upstream glass-apps.*  
*Источники: README.md glass-clawd, архитектура Voice Assistant для Glass EE*
