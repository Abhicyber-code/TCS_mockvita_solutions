# Quick Setup Script for Abhicyber-code's TCS MockVita Solutions Repository
# This script assumes you've already created the GitHub repository

# Navigate to the project directory
Set-Location "c:\Users\abhij\Downloads\tcs"

Write-Host "🚀 Quick setup for Abhicyber-code's TCS MockVita Solutions..." -ForegroundColor Green

# Your GitHub repository URL
$GITHUB_URL = "https://github.com/Abhicyber-code/tcs-mockvita-solutions.git"

# Check if git is installed
try {
    git --version
    Write-Host "✅ Git is installed" -ForegroundColor Green
} catch {
    Write-Host "❌ Git is not installed. Please install Git first." -ForegroundColor Red
    exit 1
}

# Check if already initialized
if (Test-Path ".git") {
    Write-Host "📁 Git repository already exists" -ForegroundColor Yellow
} else {
    Write-Host "📁 Initializing Git repository..." -ForegroundColor Yellow
    git init
}

# Create .gitignore if it doesn't exist
if (-not (Test-Path ".gitignore")) {
    Write-Host "📄 Creating .gitignore..." -ForegroundColor Yellow
    @"
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# PyInstaller
*.manifest
*.spec

# Unit test / coverage reports
htmlcov/
.tox/
.coverage
.coverage.*
.cache
nosetests.xml
coverage.xml
*.cover
*.log
.git
.mypy_cache
.pytest_cache
.hypothesis

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Debug files
debug_faulty.py
"@ | Out-File -FilePath ".gitignore" -Encoding UTF8
}

# Add all files
Write-Host "📦 Adding files to Git..." -ForegroundColor Yellow
git add .

# Check if we have commits
$hasCommits = git log --oneline 2>$null
if (-not $hasCommits) {
    Write-Host "💾 Creating initial commit..." -ForegroundColor Yellow
    git commit -m "Initial commit: TCS MockVita solutions with detailed explanations

- 5 complete problem solutions (Magic Stars, Reenu Circuit, Count Shapes, Mirror Maze, Faulty Segment)
- Detailed explanations for beginners
- Test cases and examples included
- Comprehensive documentation and setup guides
- Python solutions with algorithmic explanations"
}

# Set up GitHub remote
Write-Host "🔗 Setting up GitHub remote..." -ForegroundColor Yellow
git remote remove origin 2>$null
git remote add origin $GITHUB_URL

# Create main branch and push
Write-Host "🚀 Pushing to GitHub..." -ForegroundColor Yellow
git branch -M main
git push -u origin main

Write-Host ""
Write-Host "✅ Repository successfully pushed to GitHub!" -ForegroundColor Green
Write-Host "🌟 Your repository is now live at:" -ForegroundColor Cyan
Write-Host "   $GITHUB_URL" -ForegroundColor White
Write-Host ""
Write-Host "📱 Social Media Ready:" -ForegroundColor Magenta
Write-Host "🚀 Just published my TCS MockVita solutions on GitHub!" -ForegroundColor White
Write-Host "✅ 5 Problems solved with detailed explanations" -ForegroundColor White
Write-Host "✅ Perfect for programming students preparing for TCS interviews!" -ForegroundColor White
Write-Host "🔗 https://github.com/Abhicyber-code/tcs-mockvita-solutions" -ForegroundColor White
Write-Host ""
Write-Host "🎯 Next steps:" -ForegroundColor Yellow
Write-Host "1. Add repository description on GitHub" -ForegroundColor White
Write-Host "2. Add topics: python, algorithms, tcs, competitive-programming" -ForegroundColor White
Write-Host "3. Enable Issues and Discussions for community engagement" -ForegroundColor White
Write-Host "4. Share your repository link!" -ForegroundColor White