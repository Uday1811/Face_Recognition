@echo off
cls
echo ========================================
echo Starting DeepFace API Server
echo ========================================
echo.
cd /d "%~dp0"
python run_api.py
pause
