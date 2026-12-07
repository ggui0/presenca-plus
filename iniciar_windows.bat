@echo off
cd /d "%~dp0"
echo Iniciando o Presenca+...
start "Presenca+" cmd /k "cd /d "%~dp0" && (py server.py || python server.py)"
timeout /t 2 /nobreak >nul
start "" http://127.0.0.1:8000
