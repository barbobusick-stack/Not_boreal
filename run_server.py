"""Запуск сервера с пробросом портов."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import create_app

app = create_app()

print("=" * 60)
print("Сервер «Без барьеров» запущен!")
print("=" * 60)
print()
print("Локальный доступ:")
print("  http://127.0.0.1:5000")
print()
print("Локальная сеть:")
import socket
hostname = socket.gethostname()
local_ip = socket.gethostbyname(hostname)
print(f"  http://{local_ip}:5000")
print()
print("Доступ из интернета:")
print("  1. Запусти setup_port_forwarding.bat (от админа)")
print("  2. Настрой проброс портов на роутере")
print()
print("Для остановки: Ctrl+C")
print("=" * 60)
print()

app.run(host='0.0.0.0', port=5000, debug=True)
