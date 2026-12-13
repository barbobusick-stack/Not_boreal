# API Контракт — «Без барьеров»

Версия: 1.0  
Дата согласования: 8 декабря 2026 г.  
Обновления фиксируются здесь и в PROGRESS.md

## Общие правила

- **Формат:** JSON, UTF-8
- **Аутентификация:** Flask-Login сессия (cookie)
- **Коды ошибок:** 400 (неверный запрос), 401 (не авторизован), 403 (запрещено), 404 (не найдено), 422 (необрабатываемая сущность), 500 (ошибка сервера)
- **Ответ на ошибку:** `{"error": "текст", "code": 400}`
- **Даты:** ISO 8601
- **Все эндпоинты /api/*, кроме /register и /login, требуют авторизации → иначе 401**

---

## 1. Аутентификация

### 1.1. Регистрация

```
POST /register
```

**Тело запроса (форма):**
- `username` (string, required) — имя пользователя (3–50 символов)
- `email` (string, required) — email
- `password` (string, required) — пароль (мин. 6 символов)
- `default_profile` (string, required) — профиль передвижения (enum: stroller/wheelchair/dog/walk/visually_impaired/elderly)

**Успешный ответ (200):**
```json
{
  "message": "Регистрация успешна",
  "user_id": 1,
  "username": "demo"
}
```

**Ошибки:**
- 400 — неверные данные формы
- 409 — пользователь с таким email/username уже существует

---

### 1.2. Вход

```
POST /login
```

**Тело запроса (форма):**
- `email` (string, required) — email
- `password` (string, required) — пароль

**Успешный ответ (200):**
```json
{
  "message": "Вход выполнен",
  "user_id": 1,
  "username": "demo"
}
```

**Ошибки:**
- 400 — неверные данные формы
- 401 — неверный email/пароль

---

### 1.3. Выход

```
GET /logout
```

**Успешный ответ (200):**
```json
{
  "message": "Выход выполнен"
}
```

---

## 2. Объекты (Places)

### 2.1. Получить список объектов

```
GET /api/places
```

**Параметры запроса:**
- `category` (string, optional) — категория объекта
- `profile` (string, optional) — профиль передвижения (enum)
- `q` (string, optional) — поиск по названию и адресу
- `district` (string, optional) — район
- `has_ramp` (bool, optional) — true/false
- `has_elevator` (bool, optional) — true/false
- `has_wide_doors` (bool, optional) — true/false
- `has_accessible_toilet` (bool, optional) — true/false
- `has_parking` (bool, optional) — true/false
- `has_tactile_tiles` (bool, optional) — true/false

**Успешный ответ (200):**
```json
[
  {
    "id": 1,
    "name": "Поликлиника №1",
    "address": "ул. Ленина, 10",
    "lat": 55.7558,
    "lng": 37.6173,
    "category": "медицина",
    "description": "Городская поликлиника",
    "photo": "/static/uploads/12345_photo.jpg",
    "has_ramp": true,
    "has_elevator": true,
    "has_wide_doors": false,
    "has_accessible_toilet": true,
    "has_parking": true,
    "has_tactile_tiles": false,
    "created_by": 1,
    "created_at": "2026-12-08T10:00:00Z",
    "confirmations": {
      "accessible": 5,
      "not_accessible": 1
    }
  }
]
```

**Ошибки:**
- 401 — не авторизован

---

### 2.2. Получить детали объекта

```
GET /api/places/<id>
```

**Успешный ответ (200):**
```json
{
  "id": 1,
  "name": "Поликлиника №1",
  "address": "ул. Ленина, 10",
  "lat": 55.7558,
  "lng": 37.6173,
  "category": "медицина",
  "description": "Городская поликлиника",
  "photo": "/static/uploads/12345_photo.jpg",
  "has_ramp": true,
  "has_elevator": true,
  "has_wide_doors": false,
  "has_accessible_toilet": true,
  "has_parking": true,
  "has_tactile_tiles": false,
  "created_by": 1,
  "created_at": "2026-12-08T10:00:00Z",
  "confirmations": {
    "accessible": 5,
    "not_accessible": 1
  },
  "user_confirmation": {
    "is_accessible": true,
    "created_at": "2026-12-08T11:00:00Z"
  },
  "reports": [
    {
      "id": 1,
      "category": "пандус",
      "description": "Сломан пандус",
      "status": "new",
      "created_at": "2026-12-08T10:30:00Z"
    }
  ]
}
```

**Ошибки:**
- 401 — не авторизован
- 404 — объект не найден

---

### 2.3. Создать объект

```
POST /api/places
```

**Тело запроса (multipart/form-data):**
- `name` (string, required) — название
- `address` (string, required) — адрес
- `lat` (float, required) — широта
- `lng` (float, required) — долгота
- `category` (string, required) — категория
- `description` (string, optional) — описание
- `photo` (file, optional) — фото (png, jpg, jpeg, webp)
- `has_ramp` (bool, optional) — есть пандус
- `has_elevator` (bool, optional) — есть лифт
- `has_wide_doors` (bool, optional) — широкие двери
- `has_accessible_toilet` (bool, optional) — доступный туалет
- `has_parking` (bool, optional) — парковка
- `has_tactile_tiles` (bool, optional) — тактильная плитка

**Успешный ответ (201):**
```json
{
  "message": "Объект создан",
  "place_id": 1
}
```

**Ошибки:**
- 401 — не авторизован
- 400 — неверные данные
- 415 — неподдерживаемый формат фото

---

### 2.4. Подтвердить доступность объекта

```
POST /api/places/<id>/confirm
```

**Тело запроса (JSON):**
```json
{
  "is_accessible": true
}
```

**Успешный ответ (200):**
```json
{
  "message": "Голос учтён",
  "confirmations": {
    "accessible": 6,
    "not_accessible": 1
  }
}
```

**Ошибки:**
- 401 — не авторизован
- 404 — объект не найден
- 409 — уже голосовал за этот объект

---

## 3. Барьер-репорты

### 3.1. Получить список репортов

```
GET /api/reports
```

**Параметры запроса:**
- `status` (string, optional) — статус (new/resolved)
- `category` (string, optional) — категория репорта

**Успешный ответ (200):**
```json
[
  {
    "id": 1,
    "place_id": 1,
    "place_name": "Поликлиника №1",
    "category": "пандус",
    "description": "Сломан пандус",
    "photo": "/static/uploads/report_12345.jpg",
    "status": "new",
    "created_by": 1,
    "created_at": "2026-12-08T10:30:00Z"
  }
]
```

**Ошибки:**
- 401 — не авторизован

---

### 3.2. Создать репорт

```
POST /api/reports
```

**Тело запроса (multipart/form-data):**
- `place_id` (int, required) — ID объекта
- `category` (string, required) — категория
- `description` (string, required) — описание
- `photo` (file, optional) — фото

**Успешный ответ (201):**
```json
{
  "message": "Репорт создан",
  "report_id": 1
}
```

**Ошибки:**
- 401 — не авторизован
- 400 — неверные данные
- 404 — объект не найден

---

### 3.3. Обновить статус репорта

```
PATCH /api/reports/<id>
```

**Тело запроса (JSON):**
```json
{
  "status": "resolved"
}
```

**Успешный ответ (200):**
```json
{
  "message": "Статус обновлён"
}
```

**Ошибки:**
- 401 — не авторизован
- 403 — не автор репорта
- 404 — репорт не найден

---

## 4. Маршруты

### 4.1. Получить список маршрутов пользователя

```
GET /api/routes
```

**Успешный ответ (200):**
```json
[
  {
    "id": 1,
    "title": "Дом → Поликлиника",
    "description": "Ежедневный маршрут",
    "profile": "wheelchair",
    "distance_m": 1250,
    "duration_s": 900,
    "created_at": "2026-12-08T10:00:00Z",
    "updated_at": "2026-12-08T10:00:00Z",
    "points_count": 2
  }
]
```

**Ошибки:**
- 401 — не авторизован

---

### 4.2. Создать маршрут

```
POST /api/routes
```

**Тело запроса (JSON):**
```json
{
  "title": "Дом → Поликлиника",
  "description": "Ежедневный маршрут",
  "profile": "wheelchair",
  "points": [
    {
      "place_id": null,
      "lat": 55.7558,
      "lng": 37.6173,
      "note": "Дом"
    },
    {
      "place_id": 1,
      "lat": 55.7512,
      "lng": 37.6185,
      "note": "Поликлиника"
    }
  ]
}
```

**Успешный ответ (201):**
```json
{
  "message": "Маршрут создан",
  "route_id": 1,
  "geometry_geojson": {
    "type": "LineString",
    "coordinates": [[37.6173, 55.7558], [37.6185, 55.7512]]
  }
}
```

**Ошибки:**
- 401 — не авторизован
- 400 — неверные данные
- 422 — не удалось построить маршрут

---

### 4.3. Получить детали маршрута

```
GET /api/routes/<id>
```

**Успешный ответ (200):**
```json
{
  "id": 1,
  "title": "Дом → Поликлиника",
  "description": "Ежедневный маршрут",
  "profile": "wheelchair",
  "distance_m": 1250,
  "duration_s": 900,
  "created_at": "2026-12-08T10:00:00Z",
  "updated_at": "2026-12-08T10:00:00Z",
  "points": [
    {
      "id": 1,
      "place_id": null,
      "lat": 55.7558,
      "lng": 37.6173,
      "order_index": 0,
      "note": "Дом"
    },
    {
      "id": 2,
      "place_id": 1,
      "lat": 55.7512,
      "lng": 37.6185,
      "order_index": 1,
      "note": "Поликлиника"
    }
  ],
  "geometry_geojson": {
    "type": "LineString",
    "coordinates": [[37.6173, 55.7558], [37.6185, 55.7512]]
  }
}
```

**Ошибки:**
- 401 — не авторизован
- 403 — не ваш маршрут
- 404 — маршрут не найден

---

### 4.4. Обновить маршрут

```
PUT /api/routes/<id>
```

**Тело запроса (JSON):**
```json
{
  "title": "Новое название",
  "description": "Новое описание"
}
```

**Успешный ответ (200):**
```json
{
  "message": "Маршрут обновлён"
}
```

**Ошибки:**
- 401 — не авторизован
- 403 — не ваш маршрут
- 404 — маршрут не найден

---

### 4.5. Удалить маршрут

```
DELETE /api/routes/<id>
```

**Успешный ответ (200):**
```json
{
  "message": "Маршрут удалён"
}
```

**Ошибки:**
- 401 — не авторизован
- 403 — не ваш маршрут
- 404 — маршрут не найден

---

### 4.6. Построить маршрут (OSRM)

```
POST /api/routes/build
```

**Тело запроса (JSON):**
```json
{
  "from": {
    "lat": 55.7558,
    "lng": 37.6173
  },
  "to": {
    "lat": 55.7512,
    "lng": 37.6185
  },
  "profile": "wheelchair"
}
```

**Успешный ответ (200):**
```json
{
  "geometry": {
    "type": "LineString",
    "coordinates": [[37.6173, 55.7558], [37.6185, 55.7512]]
  },
  "distance": 1250,
  "duration": 900,
  "steps": [
    {
      "instruction": "Идите прямо 50 м",
      "distance_m": 50,
      "bearing_deg": 180
    },
    {
      "instruction": "Поверните направо",
      "distance_m": 30,
      "bearing_deg": 90
    }
  ]
}
```

**Ошибки:**
- 401 — не авторизован
- 422 — не удалось построить маршрут
- 503 — сервис маршрутизации недоступен

---

## 5. Профиль пользователя

### 5.1. Получить профиль

```
GET /api/profile
```

**Успешный ответ (200):**
```json
{
  "id": 1,
  "username": "demo",
  "email": "demo@example.com",
  "default_profile": "wheelchair",
  "created_at": "2026-12-08T09:00:00Z",
  "stats": {
    "places_added": 5,
    "confirmations_made": 12,
    "reports_created": 3,
    "routes_created": 2,
    "total_distance_m": 3500
  }
}
```

**Ошибки:**
- 401 — не авторизован

---

### 5.2. Обновить профиль

```
PUT /api/profile
```

**Тело запроса (JSON):**
```json
{
  "default_profile": "wheelchair"
}
```

**Успешный ответ (200):**
```json
{
  "message": "Профиль обновлён"
}
```

**Ошибки:**
- 401 — не авторизован
- 400 — неверные данные

---

## 6. Статистика

### 6.1. Получить статистику профиля

```
GET /api/profile/stats
```

**Успешный ответ (200):**
```json
{
  "places_added": 5,
  "confirmations_made": 12,
  "reports_created": 3,
  "routes_created": 2,
  "total_distance_m": 3500,
  "contribution_score": 85
}
```

**Ошибки:**
- 401 — не авторизован

---

## 7. Система

### 7.1. Проверка здоровья

```
GET /health
```

**Успешный ответ (200):**
```json
{
  "status": "ok",
  "timestamp": "2026-12-08T10:00:00Z"
}
```

---

## Обновления контракта

| Дата | Версия | Изменения |
|------|--------|-----------|
| 8 декабря 2026 | 1.0 | Первоначальная версия |
