# PostPilot Quick Start Script
# Run this script to set up and launch PostPilot

Write-Host "🤖 PostPilot Setup & Launch" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python not found. Please install Python 3.8+ from python.org" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Check if requirements are installed
Write-Host "Checking dependencies..." -ForegroundColor Yellow
$streamlitInstalled = python -c "import streamlit" 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "Installing required packages..." -ForegroundColor Yellow
    pip install -r requirements.txt
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ Packages installed successfully" -ForegroundColor Green
    } else {
        Write-Host "✗ Failed to install packages" -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "✓ Dependencies already installed" -ForegroundColor Green
}

Write-Host ""

# Display important information
Write-Host "📋 Before you start:" -ForegroundColor Cyan
Write-Host "   1. Get your Google Gemini API key from:" -ForegroundColor White
Write-Host "      https://aistudio.google.com/app/apikey" -ForegroundColor Gray
Write-Host ""
Write-Host "   2. (Optional) Get NewsAPI key from:" -ForegroundColor White
Write-Host "      https://newsapi.org/" -ForegroundColor Gray
Write-Host ""

# Ask if user wants to continue
Write-Host "Ready to launch PostPilot? (Press any key to continue or Ctrl+C to exit)" -ForegroundColor Yellow
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

Write-Host ""
Write-Host "🚀 Launching PostPilot..." -ForegroundColor Green
Write-Host ""

# Launch Streamlit
streamlit run app.py

# If streamlit exits
Write-Host ""
Write-Host "PostPilot has been closed." -ForegroundColor Cyan
