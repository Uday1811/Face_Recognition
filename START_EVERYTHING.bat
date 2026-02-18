@echo off
cls
echo ========================================
echo Ultra Fast Loan System - Complete Setup
echo ========================================
echo.
echo This will start:
echo 1. API Server (in this window)
echo 2. Ultra Fast App (in new window)
echo.
echo ========================================
echo.

cd /d "%~dp0"

echo Starting API Server...
echo.
start "Ultra Fast Loan App" cmd /k "cd /d %~dp0deepface-master && python ultra_fast_loan_app.py"

timeout /t 3 /nobreak >nul

echo.
echo ========================================
echo API Server Starting...
echo ========================================
echo.
python run_api.py
