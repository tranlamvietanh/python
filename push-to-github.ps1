#!/usr/bin/env pwsh

Write-Host "=== Git Setup and Push Script ===" -ForegroundColor Cyan

$repoPath = Get-Location
Write-Host "Repository path: $repoPath" -ForegroundColor Yellow

# Step 1: Initialize git (if not already initialized)
if (-Not (Test-Path .git)) {
    Write-Host "`n[1/6] Initializing git repository..." -ForegroundColor Green
    git init
} else {
    Write-Host "`n[1/6] Git repository already initialized" -ForegroundColor Green
}

# Step 2: Configure git user
Write-Host "`n[2/6] Configuring git user..." -ForegroundColor Green
git config user.name "Tran Lam"
git config user.email "tranlamvietanh@example.com"
git config --local user.name
git config --local user.email

# Step 3: Add all files
Write-Host "`n[3/6] Adding all files..." -ForegroundColor Green
git add .
Write-Host "Files staged: $(git diff --cached --name-only | Measure-Object -Line | Select-Object -ExpandProperty Lines) file(s)" -ForegroundColor Yellow

# Step 4: Commit
Write-Host "`n[4/6] Committing changes..." -ForegroundColor Green
git commit -m "Add finger counter app with 2-hand MediaPipe support"

# Step 5: Add remote and rename branch
Write-Host "`n[5/6] Setting up remote and branch..." -ForegroundColor Green
$remoteExists = git config --get remote.origin.url
if (-Not $remoteExists) {
    git remote add origin "https://github.com/tranlamvietanh/python.git"
    Write-Host "Remote added: https://github.com/tranlamvietanh/python.git" -ForegroundColor Yellow
} else {
    Write-Host "Remote already exists: $remoteExists" -ForegroundColor Yellow
}

git branch -M main

# Step 6: Push to GitHub
Write-Host "`n[6/6] Pushing to GitHub..." -ForegroundColor Green
Write-Host "This may prompt for authentication..." -ForegroundColor Yellow
git push -u origin main

Write-Host "`n=== Push Complete ===" -ForegroundColor Cyan
git remote -v
