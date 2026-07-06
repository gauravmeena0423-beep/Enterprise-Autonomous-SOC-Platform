@echo off
TITLE Enterprise SOC and DFIR Platform Launcher
COLOR 0B
echo ===============================================================================
echo [SYSTEM] ENTERPRISE AUTONOMOUS SOC AND DFIR PLATFORM LAUNCHER
echo ===============================================================================
echo [*] Checking Python environment...
python --version >nul 2>&1
if errorlevel 1 (
    echo [!] ERROR: Python is not installed or not in PATH!
    pause
    exit /b
)

echo [*] Installing backend dependencies...
pip install -r backend\requirements.txt --quiet

echo [*] Starting Python Flask REST API Server on Port 5000...
start "Enterprise SOC Backend Server (Port 5000)" /min cmd /k "cd backend && python app.py"

echo [*] Waiting 3 seconds for server initialization...
timeout /t 3 /nobreak >nul

echo [*] Opening Advanced UI Dashboard in browser...
start "" "frontend\index.html"

echo ===============================================================================
echo [SUCCESS] Platform launched! Do not close the backend console window.
echo ===============================================================================
