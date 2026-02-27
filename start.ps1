Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   User Management System - Startup Script" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check Python version
try {
    $pythonVersion = python --version 2>&1
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Error: Python not found. Please install Python 3.8 or higher." -ForegroundColor Red
        Read-Host "Press Enter to exit"
        exit 1
    }
    Write-Host "Detected Python version: $pythonVersion" -ForegroundColor Green
}
catch {
    Write-Host "Error: Python not found. Please install Python 3.8 or higher." -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Start backend server
Write-Host ""
Write-Host "[1/2] Starting backend server..." -ForegroundColor Yellow
Write-Host "Server will run at: http://localhost:8000" -ForegroundColor Yellow
Write-Host "Press Ctrl+C to stop server" -ForegroundColor Yellow
Write-Host ""

Set-Location backend
Start-Process cmd -ArgumentList "/k python server.py"

# Wait for server to start
Start-Sleep -Seconds 3

Write-Host ""
Write-Host "[2/2] Startup complete!" -ForegroundColor Green
Write-Host ""
Write-Host "Please access the system using:" -ForegroundColor Cyan
Write-Host "1. Open browser and visit: http://localhost:8000" -ForegroundColor Cyan
Write-Host "2. Or open frontend file: frontend\index.html" -ForegroundColor Cyan
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Backend logs will be displayed in new window" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Read-Host "Press Enter to continue"