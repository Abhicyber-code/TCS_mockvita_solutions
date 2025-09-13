# Git Setup Script for TCS MockVita Solutions Repository

# Navigate to the project directory
Set-Location "c:\Users\abhij\Downloads\tcs"

Write-Host "🚀 Setting up TCS MockVita Solutions Repository..." -ForegroundColor Green

# Check if git is installed
try {
    git --version
    Write-Host "✅ Git is installed" -ForegroundColor Green
} catch {
    Write-Host "❌ Git is not installed. Please install Git first." -ForegroundColor Red
    exit 1
}

# Initialize git repository
Write-Host "📁 Initializing Git repository..." -ForegroundColor Yellow
git init

# Create .gitignore file
Write-Host "📝 Creating .gitignore..." -ForegroundColor Yellow
@"
# Python
__pycache__/
*.pyc
*.pyo
*.pyd
.Python
env/
venv/
.venv
pip-log.txt
pip-delete-this-directory.txt
.tox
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

# Add all files to git
Write-Host "📦 Adding files to Git..." -ForegroundColor Yellow
git add .

# Create initial commit
Write-Host "💾 Creating initial commit..." -ForegroundColor Yellow
git commit -m "Initial commit: TCS MockVita solutions with detailed explanations

- 5 complete problem solutions
- Detailed explanations for beginners
- Test cases and examples
- Comprehensive documentation"

Write-Host "✅ Repository setup complete!" -ForegroundColor Green
Write-Host ""
Write-Host "🔗 Next steps:" -ForegroundColor Cyan
Write-Host "1. Create a new repository on GitHub"
Write-Host "2. Copy the repository URL"
Write-Host "3. Run: git remote add origin <YOUR_REPO_URL>"
Write-Host "4. Run: git push -u origin main"
Write-Host ""
Write-Host "📚 See GITHUB_SETUP.md for detailed instructions" -ForegroundColor Blue