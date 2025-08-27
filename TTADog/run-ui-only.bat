@echo off
title TTADog - UI Only
color 0B

echo.
echo ========================================
echo    TTADog - Starting UI Only
echo ========================================
echo.

echo Starting Angular Frontend...
cd /d "%~dp0TtaDog.UI\TtaDog.UI"

echo Clearing Angular cache...
ng cache clean

echo Starting development server...
ng serve --port 4200

echo.
echo ========================================
echo    UI URL: http://localhost:4200
echo ========================================
echo.
echo Press Ctrl+C to stop the server
echo.
