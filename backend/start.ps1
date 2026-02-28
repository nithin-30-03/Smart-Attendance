# Smart Attendance Backend Start Script (PowerShell)
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Starting Smart Attendance Backend" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if virtual environment exists
if (-Not (Test-Path ".\venv\Scripts\Activate.ps1")) {
    Write-Host "Error: Virtual environment not found!" -ForegroundColor Red
    Write-Host "Please run setup.ps1 first" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

# Start Flask server
Write-Host "Starting Flask server..." -ForegroundColor Yellow
Write-Host ""
python app.py
