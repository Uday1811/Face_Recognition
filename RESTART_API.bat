@echo off
echo ========================================
echo Restarting DeepFace API
echo ========================================
echo.
echo Press Ctrl+C in the API window to stop it first
echo Then run this script again
echo.
pause
echo.
echo Starting API with fix...
echo.
cd /d "%~dp0"
python run_api.py
