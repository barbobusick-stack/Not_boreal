@echo off
echo ========================================
echo Настройка проброса портов для «Без барьеров»
echo ========================================
echo.

echo [1] Добавляем правило в Windows Firewall...
netsh advfirewall firewall add rule name="Flask Server 5000" dir=in action=allow protocol=TCP localport=5000

if %errorlevel% equ 0 (
    echo [OK] Правило Firewall добавлено!
) else (
    echo [ERROR] Не удалось добавить правило. Запусти от имени администратора!
    goto :end
)

echo.
echo [2] Проверяем IP-адрес локальной сети...
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /c:"IPv4"') do (
    set LOCAL_IP=%%a
    goto :found_ip
)

:found_ip
set LOCAL_IP=%LOCAL_IP: =%
echo.
echo ========================================
echo ТВОЙ IP-АДРЕС В ЛОКАЛЬНОЙ СЕТИ:
echo http://%LOCAL_IP%:5000
echo ========================================
echo.
echo Чтобы открыть с другого устройства:
echo 1. Подключи устройство к той же Wi-Fi сети
echo 2. Открой в браузере: http://%LOCAL_IP%:5000
echo.
echo Для доступа из интернета (требуется роутер):
echo 1. Зайди в настройки роутера (обычно 192.168.1.1)
echo 2. Найди раздел "Port Forwarding" или "Проброс портов"
echo 3. Добавь правило: порт 5000 → %LOCAL_IP%
echo 4. Открой доступ из интернета: http://твой_внешний_ip:5000
echo.
echo Для остановки: закрой окно терминала или нажми Ctrl+C
echo.

:end
pause
