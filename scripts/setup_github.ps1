# Create GitHub repository for Italian History (run once)
# Requires: GitHub account logged in via browser, or GitHub CLI (gh)

$root = Split-Path $PSScriptRoot -Parent
Set-Location $root

Write-Host "Italian History — GitHub setup"
Write-Host ""

# Try GitHub CLI first
$gh = Get-Command gh -ErrorAction SilentlyContinue
if ($gh) {
    Write-Host "Creating repo with gh..."
    gh repo create Italian-History --public --source=. --remote=origin --push
    exit $LASTEXITCODE
}

Write-Host "GitHub CLI (gh) not found."
Write-Host ""
Write-Host "Option A — Install gh, then re-run this script:"
Write-Host "  winget install GitHub.cli"
Write-Host ""
Write-Host "Option B — Create repo manually:"
Write-Host "  1. Go to https://github.com/new"
Write-Host "  2. Repository name: Italian-History"
Write-Host "  3. Do NOT initialize with README (repo already has content)"
Write-Host "  4. Create repository, then run:"
Write-Host ""
Write-Host "     git remote set-url origin https://github.com/YOUR-USERNAME/Italian-History.git"
Write-Host "     git push -u origin master"
Write-Host ""

if (git remote get-url origin 2>$null) {
    Write-Host "Current remote: $(git remote get-url origin)"
}
