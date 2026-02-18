@echo off
echo ========================================
echo  Bank Customer Verification System
echo  Starting with Internet Access (ngrok)
echo ========================================
echo.
echo  This will start 3 services:
echo  1. DeepFace API Server (port 5005)
echo  2. Web Application (port 5001)
echo  3. ngrok Tunnel (public URL)
echo.
echo ========================================
echo.

REM Start API Server
echo [1/3] Starting DeepFace API Server...
start "DeepFace API - Port 5005" cmd /k "python run_api.py"
timeout /t 5 /nobreak

REM Start Web App
echo [2/3] Starting Web Application...
start "Web App - Port 5001" cmd /k "cd deepface-master\deepface-master\deepface-master && python web_bank_system.py"
timeout /t 5 /nobreak

REM Start ngrok
echo [3/3] Starting ngrok tunnel...
start "ngrok - Public URL" cmd /k "ngrok http 5001"
timeout /t 3 /nobreak

echo.
echo ========================================
echo  ALL SERVICES STARTED!
echo ========================================
echo.
echo  IMPORTANT:
echo  1. Check the "ngrok" window
echo  2. Look for: Forwarding https://xxx.ngrok.io
echo  3. Copy and share that URL!
echo.
echo  Local Access:  http://localhost:5001
echo  Public Access: https://xxx.ngrok.io (see ngrok window)
echo.
echo  Keep all windows open while using the app!
echo ========================================
echo.
pause
