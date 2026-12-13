# 🚫 Без барьеров — Карта доступной городской среды

Интерактивная карта доступной городской инфраструктуры для людей с ограниченными возможностями.

## 📋 Содержание

- [Функционал](#функционал)
- [Быстрый старт](#быстрый-старт)
- [Запуск в Docker](#запуск-в-docker)
- [Локальная разработка](#локальная-разработка)
- [Карта России](#карта-россии)
- [API документация](#api-документация)
- [Тестовые аккаунты](#тестовые-аккаунты)

## 🎯 Функционал

- ✅ Интерактивная карта объектов по всей России
- ✅ Модерация объектов администратором
- ✅ Построение маршрутов с учетом доступности
- ✅ Режим пошаговой навигации
- ✅ Система барьер-репортов
- ✅ Логирование действий пользователей
- ✅ Геокодирование адресов (Nominatim)
- ✅ Фолбэк маршрутов при недоступности Valhalla

## 🚀 Быстрый старт

### Требования

- Docker и Docker Compose (для Docker-развертывания)
- Или Python 3.11+ (для локальной разработки)

### Запуск в Docker (рекомендуется)

```bash
# 1. Клонируйте репозиторий
git clone <repository-url>
cd not_barer

# 2. Создайте файл .env
cp .env.example .env

# 3. Запустите приложение
docker compose up --build

# Приложение доступно по адресу:
# - Веб-интерфейс: http://localhost:5000
# - Health check: http://localhost:5000/health
```

### Локальная разработка

```bash
# 1. Создайте виртуальное окружение
python -m venv .venv

# 2. Активируйте окружение
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# 3. Установите зависимости
pip install -r requirements.txt

# 4. Создайте файл .env (опционально)
cp .env.example .env

# 5. Запустите приложение
python main.py

# Приложение доступно по адресу: http://localhost:5000
```

## 🐳 Запуск в Docker

### Структура Docker-файлов

- `Dockerfile` — Multi-stage build для production
- `docker-compose.yml` — Оркестрация сервисов
- `entrypoint.sh` — Автоматический seed данных
- `.env.example` — Пример переменных окружения

### Volumes

Данные сохраняются между перезапусками:

- `db_data` — База данных SQLite (`instance/bez_barierov.db`)
- `uploads_data` — Загруженные фотографии (`static/uploads/`)

### Остановка и удаление

```bash
# Остановить сервисы
docker compose down

# Остановить и удалить volumes (удалит все данные!)
docker compose down -v
```

### Переменные окружения

| Переменная | Описание | По умолчанию |
|------------|----------|--------------|
| `SECRET_KEY` | Секретный ключ Flask | `change-me-in-production` |
| `DATABASE_URL` | URL базы данных | `sqlite:////app/instance/bez_barierov.db` |
| `TILE_URL` | URL тайлов карты | `https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png` |
| `UPLOAD_FOLDER` | Папка для загрузок | `/app/static/uploads` |
| `FLASK_ENV` | Режим Flask | `production` |

## 🗺️ Карта России

### Текущая реализация

- Центр карты: [61.5240, 105.3188] (Сибирь), зум 3
- Автоматическая подстройка зума при загрузке объектов
- Поддержка локальных тайлов через `TILE_URL`

### Использование локальных тайлов (опционально)

Для работы без внешнего интернета:

1. Скачайте extract России:
   ```bash
   wget http://download.geofabrik.de/europe/russia-latest.osm.pbf
   ```

2. Запустите локальный тайл-сервер:
   ```bash
   docker run -d -p 8080:80 \
     -v $(pwd)/russia-latest.osm.pbf:/data.osm.pbf \
     overv/openstreetmap-tile-server import -a /data.osm.pbf
   ```

3. Установите `TILE_URL=http://localhost:8080/tile/{z}/{x}/{y}.png` в `.env`

## 📚 API документация

- **Основной контракт:** `API_CONTRACT.md`
- **Документация прогресса:** `docs/PROGRESS_BACK.md`

### Основные endpoints

| Метод | URL | Описание |
|-------|-----|----------|
| GET | `/api/places` | Список объектов |
| POST | `/api/places` | Добавить объект |
| POST | `/api/places/<id>/confirm` | Голосование за доступность |
| POST | `/api/routes/build` | Построить маршрут |
| GET | `/api/user/logs` | Логи пользователя |
| GET | `/api/admin/pending_places` | Заявки на модерации (admin) |

## 👥 Тестовые аккаунты

| Роль | Email | Пароль |
|------|-------|--------|
| Админ | `admin@test.com` | `admin123` |
| Пользователь | `ivan@test.com` | `ivan123` |
| Пользователь | `maria@test.com` | `maria123` |

## 🧪 Тестирование

```bash
# Запустить все тесты
python test_complete.py

# Проверить API endpoints
python test_all_endpoints.py
```

## 📝 Структура проекта

```
not_barer/
├── app/                  # Основной пакет приложения
│   ├── models.py         # Модели БД (User, Place, Route, etc.)
│   ├── forms.py          # WTForms
│   ├── main.py           # Страницы (routes для HTML)
│   ├── routes.py         # API endpoints
│   ├── config.py         # Конфигурация
│   └── extensions.py     # db, login_manager
├── templates/            # Jinja2 шаблоны
├── static/               # Статические файлы (CSS, JS, uploads)
├── instance/             # База данных SQLite
├── docs/                 # Документация
├── Dockerfile            # Docker конфиг
├── docker-compose.yml    # Docker Compose
├── entrypoint.sh         # Entrypoint скрипт
├── requirements.txt      # Python зависимости
├── .env.example          # Пример переменных окружения
└── README.md             # Этот файл
```

## 🔧 Решение проблем

### Порт 5000 уже занят

```bash
# Найти процесс на порту 5000
netstat -ano | findstr :5000

# Убить процесс (замените PID)
taskkill /PID <PID> /F
```

### Ошибка базы данных

```bash
# Удалить старую БД и пересоздать
del instance\bez_barierov.db
python seed_data.py
```

### Docker не запускается

```bash
# Пересобрать образ
docker compose down
docker compose build --no-cache
docker compose up
```

## 📄 Лицензия

© 2026 «Без барьеров». Все права защищены.

## 👥 Авторы

Проект разрабатывается командой Kiro (Frontend) и GigaCode (Backend).
