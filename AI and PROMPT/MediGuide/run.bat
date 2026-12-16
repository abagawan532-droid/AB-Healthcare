@echo off
title AB Healthcare - AI Healthcare Assistance Chatbot
echo ======================================================================
echo         AB Healthcare - AI-Powered Healthcare Assistance Chatbot
echo   50+ Conditions ^| Symptoms ^| Medicines ^| Reports ^| Service Finder
echo ======================================================================
echo.

cd /d "%~dp0"

IF EXIST "venv\Scripts\python.exe" (
    set "PYTHON_EXE=venv\Scripts\python.exe"
) ELSE IF EXIST ".venv\Scripts\python.exe" (
    set "PYTHON_EXE=.venv\Scripts\python.exe"
) ELSE IF EXIST "%LOCALAPPDATA%\Programs\Python\Python311\python.exe" (
    set "PYTHON_EXE=%LOCALAPPDATA%\Programs\Python\Python311\python.exe"
) ELSE (
    set "PYTHON_EXE=python"
)

echo [INFO] Starting AB Healthcare at http://127.0.0.1:5050 ...
start http://127.0.0.1:5050
"%PYTHON_EXE%" app.py

pause
