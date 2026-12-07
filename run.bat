@echo off
cd /d "%~dp0"

taskkill /F /IM "ollama app.exe" >nul 2>&1
taskkill /F /IM ollama.exe >nul 2>&1

set OLLAMA_MODELS=%~dp0models
start "Ollama Local" /B ollama serve >nul 2>&1
timeout /t 2 >nul

start "Backend IA" cmd /k "cd /d %~dp0backend && py -m uvicorn app.main:app --host 127.0.0.1 --port 8000"
start "Frontend Web" cmd /k "py -m http.server 5500 -d %~dp0frontend"

timeout /t 3 >nul
start http://127.0.0.1:5500/index.html