@echo off
cd /d "%~dp0"

for /f "tokens=5" %%a in ('netstat -aon ^| findstr :8000 ^| findstr LISTENING') do taskkill /F /PID %%a >nul 2>&1
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :5500 ^| findstr LISTENING') do taskkill /F /PID %%a >nul 2>&1

taskkill /F /IM "ollama app.exe" >nul 2>&1
taskkill /F /IM ollama.exe >nul 2>&1

set "OLLAMA_MODELS=%~dp0models"
start "Ollama Local" /B ollama serve >nul 2>&1
timeout /t 2 >nul

cd /d "%~dp0backend"
start "Backend IA" cmd /k py -m uvicorn app.main:app --host 127.0.0.1 --port 8000

cd /d "%~dp0frontend"
start "Frontend Web" cmd /k py -m http.server 5500 --bind 127.0.0.1

timeout /t 5 >nul
start http://127.0.0.1:5500/index.html