@echo off
setlocal enabledelayedexpansion

cd /d "C:\Users\HP\Downloads\pythonlamtoan-main\pythonlamtoan-main"

echo ===== Git Setup and Push =====
echo.

echo [1] Initializing git repository...
git init
echo.

echo [2] Configuring user...
git config user.name "Tran Lam"
git config user.email "tranlamvietanh@example.com"
echo.

echo [3] Staging files...
git add .
echo.

echo [4] Committing...
git commit -m "Add finger counter app with 2-hand MediaPipe and OpenCV support"
echo.

echo [5] Adding remote...
git remote add origin https://github.com/tranlamvietanh/python.git 2>nul
echo.

echo [6] Setting branch to main...
git branch -M main
echo.

echo [7] Pushing to GitHub...
echo Note: You may be prompted for GitHub credentials...
echo.
git push -u origin main

echo.
echo ===== Complete =====
git remote -v
pause
