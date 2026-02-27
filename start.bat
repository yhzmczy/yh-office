@echo off

REM 简单启动脚本
cls
echo User Management System
echo =====================
echo.

REM Check Python
python --version
if errorlevel 1 (
    echo Error: Python not found
    pause
    exit
)

echo.
echo Starting backend server...
echo Server address: http://localhost:8000
echo.

REM Start server
cd backend
python server.py

pause