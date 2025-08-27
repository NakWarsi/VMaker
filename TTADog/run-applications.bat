@echo off
title TTADog - Run Applications
color 0A

echo.
echo ========================================
echo    TTADog - Starting Applications
echo ========================================
echo.

echo Checking prerequisites...

REM Check if .NET is installed
dotnet --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ .NET SDK is not installed or not in PATH
    echo Please install .NET 8 SDK from: https://dotnet.microsoft.com/download
    pause
    exit /b 1
)
echo ✅ .NET SDK found

REM Check if Node.js is installed
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Node.js is not installed or not in PATH
    echo Please install Node.js from: https://nodejs.org/
    pause
    exit /b 1
)
echo ✅ Node.js found

REM Check if Angular CLI is installed
ng version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Angular CLI is not installed
    echo Installing Angular CLI globally...
    npm install -g @angular/cli
    if %errorlevel% neq 0 (
        echo ❌ Failed to install Angular CLI
        pause
        exit /b 1
    )
)
echo ✅ Angular CLI found

echo.
echo Starting Backend (.NET 8 API)...
start "TTADog Backend" cmd /k "cd /d %~dp0TTADog.API && dotnet run"

echo Waiting 5 seconds for backend to initialize...
timeout /t 5 /nobreak > nul

echo.
echo Starting Frontend (Angular)...
start "TTADog Frontend" cmd /k "cd /d %~dp0TtaDog.UI\TtaDog.UI && ng serve --port 4200"

echo.
echo ========================================
echo    Application URLs:
echo    Backend:  https://localhost:7001
echo    Frontend: http://localhost:4200
echo    Swagger:  https://localhost:7001/swagger
echo ========================================
echo.
echo Both applications are starting...
echo Please wait a few moments for them to fully load.
echo.
echo Close this window when done.
echo.

pause
