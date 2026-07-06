@echo off
title ENTERPRISE SOC AND DFIR - 28 LAYER COMMAND CENTER
cd /d "C:\Users\gaura\OneDrive\Desktop\soc\backend"
echo ==============================================================================
echo  [1/2] LAUNCHING BACKEND REST API ENGINE ON PORT 5000...
echo ==============================================================================
start "SOC_Backend_Server" /min python app.py
ping 127.0.0.1 -n 3 > nul
echo ==============================================================================
echo  [2/2] OPENING COMMAND CENTER WEB DASHBOARD IN BROWSER...
echo ==============================================================================
start "" "http://localhost:5000/index.html"
exit /b 0
