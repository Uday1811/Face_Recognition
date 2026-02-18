@echo off
cls
echo ========================================
echo ULTRA FAST Loan Eligibility System
echo ========================================
echo.
echo Starting application...
echo.
echo INSTRUCTIONS:
echo 1. Left side: Register person (select image, click INSTANT REGISTER)
echo 2. Right side: Verify in group (select image, click INSTANT VERIFY)
echo.
echo Watch the progress bars to see what's happening!
echo.
echo ========================================
echo.

cd /d "%~dp0"
python ultra_fast_loan_app.py

pause
