# Модуль отзывов и рейтингов (Review & Rating Module)

Прототип модуля отзывов и рейтингов для интернет-магазина или образовательной платформы — два микросервиса, взаимодействующих через HTTP-вебхук.

## Состав
- **Review Service** (порт 8000) — CRUD отзывов и валидация оценок.
- **Notification Service** (порт 8001) — приём событий о новых отзывах и логирование.

## Требования
- Windows 10/11
- Python 3.11+ (рекомендуется 3.12)
- PowerShell 5.1 или новее

> **Важно:** `task_service` имеет **вложенную** структуру (`task_service\task_service\main.py`),
> а `notification_service` — **плоскую** (`notification_service\main.py`).
> Из-за этого команды запуска для сервисов различаются.

## Установка

Открой PowerShell в корне проекта (`C:\Users\lolke\Desktop\02.02`):

```powershell
# 1. Создать виртуальное окружение
python -m venv .venv

# 2. Разрешить выполнение скриптов (один раз)
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned

# 3. Активировать venv
.\.venv\Scripts\Activate.ps1

# 4. Установить зависимости
pip install -r requirements.txt
```

> Если PowerShell блокирует активацию, выполни один раз:
> ```powershell
> Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
> ```

## Запуск

### Терминал 1 — Task Service (порт 8000)

```powershell
cd C:\Users\инет\Desktop\02.02
.\.venv\Scripts\Activate.ps1

# PYTHONPATH нужен из-за вложенной структуры и плоских импортов внутри кода
$env:PYTHONPATH = "C:\Users\инет\Desktop\02.02\task_service;C:\Users\инет\Desktop\02.02\task_service\task_service"

uvicorn task_service.task_service.main:app --reload --port 8000
```

### Терминал 2 — Notification Service (порт 8001)

```powershell
cd C:\Users\инет\Desktop\02.02
.\.venv\Scripts\Activate.ps1

uvicorn notification_service.main:app --reload --port 8001
```

> `notification_service` имеет плоскую структуру — `PYTHONPATH` не требуется.

### Ожидаемый вывод

```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [...]
INFO:     Application startup complete.
```

## Проверка

### Swagger UI (в браузере)
- Task Service: http://localhost:8000/docs
- Notification Service: http://localhost:8001/docs

### Создание задачи (PowerShell)

PowerShell не поддерживает `curl -d` в bash-стиле — используй `Invoke-RestMethod`:

```powershell
Invoke-RestMethod -Uri http://localhost:8000/api/tasks `
  -Method Post `
  -ContentType "application/json" `
  -Body '{"title":"Купить молоко","description":"2 литра"}'
```

Либо через `curl.exe`:

```powershell
curl.exe -X POST http://localhost:8000/api/tasks `
  -H "Content-Type: application/json" `
  -d "{\"title\":\"Купить молоко\",\"description\":\"2 литра\"}"
```

### Получение списка задач

```powershell
Invoke-RestMethod -Uri http://localhost:8000/api/tasks -Method Get
```

## Тесты

Запускай **из корня проекта** (`C:\Users\инет\Desktop\02.02`), иначе pytest не увидит пакеты:

```powershell
cd C:\Users\инет\Desktop\02.02
.\.venv\Scripts\Activate.ps1

# Тесты task_service (нужен PYTHONPATH из-за вложенной структуры)
$env:PYTHONPATH = "C:\Users\инет\Desktop\02.02\task_service;C:\Users\инет\Desktop\02.02\task_service\task_service"
pytest task_service -v

# Тесты notification_service
pytest notification_service -v
```

### Если pytest падает с `ModuleNotFoundError`

Создай в корне проекта файл `conftest.py`:

```powershell
@"
import sys
from pathlib import Path

ROOT = Path(__file__).parent
for p in [
    ROOT,
    ROOT / "task_service",
    ROOT / "task_service" / "task_service",
    ROOT / "notification_service",
]:
    sys.path.insert(0, str(p))
"@ | Out-File -Encoding utf8 conftest.py
```

После этого тесты запускаются **без** `PYTHONPATH`:

```powershell
pytest task_service -v
pytest notification_service -v
```

## Остановка сервисов

В каждом терминале нажми `Ctrl+C`.

## Частые проблемы

| Симптом | Причина | Решение |
|---|---|---|
| `source : Имя "source" не распознано` | Команда для bash, а у тебя PowerShell | Используй `.\.venv\Scripts\Activate.ps1` |
| `Лексема "&&" не является допустимым разделителем` | `&&` не поддерживается в PowerShell 5.1 | Выполняй команды по одной или используй `;` |
| `Could not import module "main"` | `main.py` не в


текущей

папке | Укажи полный путь через точки: `task_service.task_service.main:app` |
| `No module named 'models'` / `'storage'` | Плоские импорты при вложенной структуре | Задай `PYTHONPATH` с обеими папками |
| `No module named 'notification_service'` | Запуск из папки сервиса, а не из корня | Запускай uvicorn **из корня** `02.02` |
| `pytest` собирает `0 items` | Запуск из папки сервиса | Запускай pytest из корня `02.02` |
| `ModuleNotFoundError` в тестах | Импорт `from main import app` не находит модуль | Добавь `conftest.py` (см. выше) |

> Внимание! Перед запуском убедитесь, что порт 8000 свободен.

Выполнили работу студенты группы 3-1П11
Майоров В.Д.
Сизов Д.С.
