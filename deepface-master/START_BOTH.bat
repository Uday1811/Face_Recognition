@echo off
cls
echo ========================================
echo Ultra Fast Loan System
echo ========================================
echo.
echo Starting API Server and Application...
echo.
cd /d "%~dp0"

echo [1/2] Starting API Server in new window...
start "DeepFace API Server" cmd /k "cd /d %~dp0 && python run_api.py"

echo [2/2] Waiting 5 seconds for API to start...
timeout /t 5 /nobreak

echo [2/2] Starting Ultra Fast Loan App...
python ultra_fast_loan_app.py

pause
