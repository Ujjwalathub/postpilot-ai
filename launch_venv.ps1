# PostPilot Launch Script (with Virtual Environment)
# This script uses the virtual environment automatically

Write-Host "🤖 PostPilot Launcher (Virtual Environment)" -ForegroundColor Cyan
Write-Host "===========================================" -ForegroundColor Cyan
Write-Host ""

# Check if we're in the right directory
$currentDir = Get-Location
if (-not (Test-Path "app.py")) {
    Write-Host "❌ Error: app.py not found!" -ForegroundColor Red
    Write-Host "Please run this script from the PostPilot directory" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Try: cd 'e:\Gen AI\PostPilot'" -ForegroundColor Gray
    pause
    exit 1
}

# Check if virtual environment exists
if (-not (Test-Path "venv\Scripts\python.exe")) {
    Write-Host "⚠️ Virtual environment not found!" -ForegroundColor Yellow
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
    
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ Failed to create virtual environment" -ForegroundColor Red
        pause
        exit 1
    }
    
    Write-Host "✓ Virtual environment created" -ForegroundColor Green
    Write-Host ""
}

# Check if packages are installed
Write-Host "Checking dependencies..." -ForegroundColor Yellow
$streamlitCheck = & venv\Scripts\python.exe -c "import streamlit" 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "Installing required packages..." -ForegroundColor Yellow
    & venv\Scripts\python.exe -m pip install --upgrade pip -q
    & venv\Scripts\pip.exe install -r requirements.txt
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ Packages installed successfully" -ForegroundColor Green
    } else {
        Write-Host "❌ Failed to install packages" -ForegroundColor Red
        pause
        exit 1
    }
} else {
    Write-Host "✓ Dependencies already installed" -ForegroundColor Green
}

Write-Host ""

# Display important information
Write-Host "📋 Before you start, make sure you have:" -ForegroundColor Cyan
Write-Host ""
Write-Host "   ✓ Google Gemini API key" -ForegroundColor White
Write-Host "     Get it from: https://aistudio.google.com/app/apikey" -ForegroundColor Gray
Write-Host ""
Write-Host "   ✓ (Optional) NewsAPI key for live trends" -ForegroundColor White
Write-Host "     Get it from: https://newsapi.org/" -ForegroundColor Gray
Write-Host ""

# Display virtual environment info
Write-Host "🌐 Using Virtual Environment:" -ForegroundColor Green
Write-Host "   Location: .\venv\" -ForegroundColor Gray
$pythonVersion = & venv\Scripts\python.exe --version
Write-Host "   Python: $pythonVersion" -ForegroundColor Gray
Write-Host ""

# Ask if user wants to continue
Write-Host "Press any key to launch PostPilot... (or Ctrl+C to exit)" -ForegroundColor Yellow
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

Write-Host ""
Write-Host "🚀 Launching PostPilot..." -ForegroundColor Green
Write-Host "   The app will open in your browser automatically" -ForegroundColor Gray
Write-Host "   Press Ctrl+C in this window to stop the server" -ForegroundColor Gray
Write-Host ""

# Launch Streamlit using the virtual environment Python
& venv\Scripts\python.exe -m streamlit run app.py

# If streamlit exits
Write-Host ""
Write-Host "PostPilot has been closed." -ForegroundColor Cyan
Write-Host "Thank you for using PostPilot! 🤖" -ForegroundColor Cyan
pause
