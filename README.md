# «Без барьеров» — Карта доступной городской среды

**Веб-приложение для поиска и отметки доступных городских объектов для людей с ограниченными возможностями здоровья (ОВЗ).**

## 📖 О проекте

**Проблема:** Люди с ОВЗ, пожилые граждане и родители с колясками не могут заранее узнать, доступен ли городской объект (есть ли пандус, лифт, широкие двери, доступный туалет). Информация разрознена, отсутствует единая база.

**Решение:** Интерактивная карта доступности, которая позволяет находить доступные места, проверять их по чек-листу, добавлять новые объекты, сообщать о барьерах и сохранять избранные маршруты.

**Целевая аудитория:** Люди с ОВЗ, пожилые люди с ограниченной подвижностью, родители с колясками, люди с временными травмами, волонтёры и соцработники.

## 🚀 Функциональные возможности

*   **Аутентификация:** Регистрация, вход/выход, личный кабинет со статистикой.
*   **Карта и объекты:** Интерактивная карта (Leaflet + OpenStreetMap) с маркерами. Фильтрация по категориям и типу доступности (пандус, лифт, туалет, парковка). Поиск по названию и адресу.
*   **Карточка объекта:** Фото, описание, чек-лист доступности, рейтинг подтверждений.
*   **Добавление объектов:** Авторизованные пользователи могут добавлять новые места с координатами и фото.
*   **Подтверждения и репорты:** Голосование «доступно/не доступно» (один голос на пользователя). Создание барьер-репортов с описанием и фото.
*   **Избранные маршруты:** Создание маршрутов из выбранных точек, сохранение в БД, пошаговый режим «Пройти» (текущая → следующая точка).
*   **Доступность:** Режим повышенной доступности (крупный шрифт, высокий контраст), адаптивность под мобильные устройства, экспорт списка объектов в CSV.

## 🛠 Технологический стек

*   **Backend:** Python 3.10+, Flask
*   **ORM:** Flask-SQLAlchemy
*   **База данных:** SQLite
*   **Аутентификация:** Flask-Login, Flask-WTF (формы)
*   **Frontend:** Bootstrap 5 (CDN), HTML5, CSS3, JavaScript
*   **Карты:** Leaflet + OpenStreetMap (без API-ключа)
*   **Хостинг:** Render / PythonAnywhere / Railway

## 📂 Структура проекта

```text
bez_barierov/
├── app.py                 # Основной файл приложения
├── models.py              # Модели базы данных
├── forms.py               # Формы Flask-WTF
├── requirements.txt       # Зависимости Python
├── README.md              # Этот файл
├── TZ.md                  # Техническое задание
├── API_CONTRACT.md        # Контракт API
├── PROGRESS_FRONT.md      # Прогресс фронтенда
├── PROGRESS_BACK.md       # Прогресс бэкенда
├── static/
│   ├── css/style.css
│   ├── js/map.js
│   ├── js/routes.js
│   └── uploads/           # Загруженные фото
└── templates/             # HTML-шаблоны (Jinja2)
    ├── base.html
    ├── index.html
    ├── map.html
    ├── objects.html
    ├── object_detail.html
    ├── object_add.html
    ├── reports.html
    ├── profile.html
    ├── login.html
    ├── register.html
    ├── about.html
    ├── routes.html
    ├── route_detail.html
    └── route_create.html
📊 Модель данных
User: id, username, email, password_hash, created_at.

Place: id, name, address, lat, lng, category, description, photo, чек-лист (has_ramp, has_elevator, has_wide_doors, has_accessible_toilet, has_parking, has_tactile_tiles), created_by, created_at.

Confirmation: id, place_id, user_id, is_accessible (bool), created_at. Уникальная пара (place_id, user_id).

BarrierReport: id, place_id, user_id, category, description, photo, status (new/resolved), created_at.

Route: id, user_id, title, description, created_at, updated_at.

RoutePoint: id, route_id, place_id (nullable), lat, lng, order_index, note.

🏁 Запуск проекта (Локально)
Клонируйте репозиторий:

bash
git clone https://github.com/ваш-username/bez_barierov.git
cd bez_barierov
Создайте виртуальное окружение и активируйте его:

bash
python -m venv venv
# Для Windows:
venv\Scripts\activate
# Для Linux/Mac:
source venv/bin/activate
Установите зависимости:

bash
pip install -r requirements.txt
Запустите приложение:

bash
python app.py
Откройте браузер и перейдите по адресу: http://127.0.0.1:5000

🧪 Тестовые данные для входа
(Заполните после создания базы данных)

Логин: admin@example.com

Пароль: password123

👥 Команда проекта
Frontend: Kiro (ИИ-агент)

Backend: GigaCode (ИИ-агент)

Оператор: [Ваше Имя]

📄 Лицензия
Проект создан в рамках хакатона. Все права защищены.

text

### Что нужно будет сделать вручную после создания файла:
1.  В разделе **«Тестовые данные для входа»** впишите реальные логин и пароль, которые создадутся в вашей базе данных (или удалите этот раздел, если база пустая).
2.  В разделе **«Команда проекта»** замените `[Ваше Имя]` на имя оператора.
3.  В ссылке для клонирования (`git clone`) замените `ваш-username` на ваш реальный никнейм на GitHub.
