@echo off
title ENTERPRISE SOC AND DFIR PLATFORM - MASTER LAUNCHER
color 0B
echo ==============================================================================
echo   STARTING ENTERPRISE SOC AND DFIR PLATFORM (v2.0-PROD)
echo ==============================================================================
echo [*] Launching Python Flask REST API Server on Port 5000...
start "SOC Backend API Server (Port 5000)" /min cmd /c "cd /d C:\Users\gaura\OneDrive\Desktop\soc\backend && python app.py"

echo [*] Waiting 3 seconds for API Server to bind...
python -c "import time; time.sleep(3)"

echo [*] Launching 28-Layer Executive UI Command Center in Web Browser...
start "" "C:\Users\gaura\OneDrive\Desktop\soc\frontend\index.html"

echo ==============================================================================
echo [SUCCESS] PLATFORM IS LIVE AND RUNNING!
echo           Backend URL : http://localhost:5000/
echo           Frontend UI : C:\Users\gaura\OneDrive\Desktop\soc\frontend\index.html
echo ==============================================================================
exit /b 0
