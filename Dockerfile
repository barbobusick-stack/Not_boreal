# ============================================
# Dockerfile для проекта "Без барьеров"
# Multi-stage build для production
# ============================================

# Этап 1: Сборка зависимостей
FROM python:3.11-slim AS builder

# Устанавливаем переменные окружения
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Устанавливаем системные зависимости
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Копируем requirements для установки зависимостей
COPY requirements.txt /app/requirements.txt

# Создаем директорию приложения
WORKDIR /app

# Устанавливаем Python зависимости
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Этап 2: Production
FROM python:3.11-slim AS production

# Устанавливаем переменные окружения
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    FLASK_ENV=production

# Создаем непривилегированного пользователя
RUN groupadd -r appuser && useradd -r -g appuser -d /app -s /sbin/nologin appuser

# Устанавливаем системные зависимости (для curl healthcheck)
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Копируем зависимости из builder
COPY --from=builder /usr/local/lib/python3.11/site-packages \
    /usr/local/lib/python3.11/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Создаем директорию приложения
WORKDIR /app

# Копируем код приложения
COPY --chown=appuser:appuser app/ /app/app/
COPY --chown=appuser:appuser templates/ /app/templates/
COPY --chown=appuser:appuser static/ /app/static/
COPY --chown=appuser:appuser main.py /app/
COPY --chown=appuser:appuser seed_data.py /app/
COPY --chown=appuser:appuser entrypoint.sh /app/
COPY --chown=appuser:appuser requirements.txt /app/

# Создаем директории для данных
RUN mkdir -p /app/instance /app/static/uploads && \
    chown -R appuser:appuser /app

# Переключаемся на непривилегированного пользователя
USER appuser

# Открываем порт 5000
EXPOSE 5000

# Healthcheck
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:5000/health || exit 1

# Запускаем gunicorn
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "--timeout", "120", "main:create_app()"]
