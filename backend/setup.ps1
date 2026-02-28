# Smart Attendance Backend Setup Script (PowerShell) - Windows Compatible
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Smart Attendance Backend Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Create virtual environment
Write-Host "Step 1: Creating virtual environment..." -ForegroundColor Yellow
python -m venv venv
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error: Failed to create virtual environment" -ForegroundColor Red
    Write-Host "Make sure Python is installed and in PATH" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}
Write-Host "Virtual environment created" -ForegroundColor Green
Write-Host ""

# Step 2: Activate virtual environment
Write-Host "Step 2: Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1
Write-Host "Virtual environment activated" -ForegroundColor Green
Write-Host ""

# Step 3: Upgrade pip
Write-Host "Step 3: Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip
Write-Host "Pip upgraded" -ForegroundColor Green
Write-Host ""

# Step 4: Install basic dependencies
Write-Host "Step 4: Installing basic dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error: Failed to install basic dependencies" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}
Write-Host "Basic dependencies installed" -ForegroundColor Green
Write-Host ""

# Step 5: Install face_recognition (optional but recommended)
Write-Host "Step 5: Installing face_recognition..." -ForegroundColor Yellow
Write-Host "This may take several minutes and requires C++ build tools..." -ForegroundColor Yellow
Write-Host ""
Write-Host "Would you like to install face_recognition now? (Y/N)" -ForegroundColor Cyan
Write-Host "Note: You can skip this and run .\install_face_recognition.ps1 later" -ForegroundColor Gray
$response = Read-Host

if ($response -eq "Y" -or $response -eq "y") {
    Write-Host ""
    Write-Host "Installing CMake..." -ForegroundColor Cyan
    pip install cmake
    
    Write-Host "Installing dlib (this may take 5-10 minutes)..." -ForegroundColor Cyan
    pip install dlib-binary
    
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Pre-built wheel failed, trying to build from source..." -ForegroundColor Yellow
        pip install dlib
    }
    
    Write-Host "Installing face_recognition..." -ForegroundColor Cyan
    pip install face-recognition
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host "Face recognition installed successfully!" -ForegroundColor Green
    }
    else {
        Write-Host "Face recognition installation failed" -ForegroundColor Yellow
        Write-Host "The app will work in demo mode without real face recognition" -ForegroundColor Yellow
        Write-Host "To install later, run: .\install_face_recognition.ps1" -ForegroundColor Cyan
    }
}
else {
    Write-Host "Skipping face_recognition installation" -ForegroundColor Yellow
    Write-Host "The app will work in demo mode" -ForegroundColor Yellow
    Write-Host "To install later, run: .\install_face_recognition.ps1" -ForegroundColor Cyan
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "To start the server, run: .\start.ps1" -ForegroundColor Yellow
Write-Host ""
Read-Host "Press Enter to exit"
