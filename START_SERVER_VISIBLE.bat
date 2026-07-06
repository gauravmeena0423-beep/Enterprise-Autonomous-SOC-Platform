@echo off
title ENTERPRISE SOC & DFIR - VISIBLE DEBUG SERVER
cd /d "C:\Users\gaura\OneDrive\Desktop\soc\backend"
echo ==============================================================================
echo  STARTING PYTHON REST API SERVER IN VISIBLE MODE...
echo ==============================================================================
python app.py
echo ==============================================================================
echo  SERVER TERMINATED. CHECK ERRORS ABOVE.
echo ==============================================================================
pause
