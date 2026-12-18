
@echo off
title My To-Do List Website

cd /d "%~dp0"

echo ==============================
echo     MY TO-DO LIST WEBSITE
echo ==============================
echo.

echo Starting Flask backend...

start "" cmd /c "timeout /t 3 >nul & start http://127.0.0.1:5000"

py app.py

pause
