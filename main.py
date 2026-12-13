"""
Без барьеров — основной файл приложения
Структура:
  app/
    __init__.py    - инициализация пакета
    extensions.py  - db, login_manager
    config.py      - конфигурация
    models.py      - модели БД
    forms.py       - формы
    main.py        - основные страницы
    routes.py      - API endpoints
"""
import os
from flask import Flask
from app.config import Config
from app.extensions import db, login_manager


def create_app(config_class=Config):
    """Создание и конфигурация Flask-приложения."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Инициализация расширений
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'main.login'
    login_manager.login_message_category = 'info'

    # Импорт User для user_loader
    from app.models import User  # noqa: F401

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    # JSON unauthorized handler для API
    from flask import request, jsonify
    
    @login_manager.unauthorized_handler
    def unauthorized():
        if request.path.startswith('/api/'):
            return jsonify({'error': 'Требуется авторизация', 'code': 401}), 401
        return None

    # Регистрация blueprint
    from app.main import main_bp
    from app.routes import api_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp)

    # Health check endpoint для Docker
    @app.route('/health')
    def health():
        from flask import jsonify
        return jsonify({'status': 'ok'}), 200

    # Создание таблиц БД
    with app.app_context():
        db.create_all()

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)
