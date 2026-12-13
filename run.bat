@echo off
cd /d "%~dp0"
echo Installing dependencies...
.venv\Scripts\python.exe -m pip install -r requirements.txt > nul 2>&1
echo.
echo Starting server...
echo Open http://localhost:5000 in your browser
echo.
.venv\Scripts\python.exe app.py
pause
