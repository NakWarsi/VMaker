@echo off
title TTADog - TextToImageDog Application
color 0A

echo.
echo ========================================
echo    TTADog - TextToImageDog Application
echo ========================================
echo.

echo Starting Backend (.NET 8 API)...
start "TTADog Backend" cmd /k "cd TTADog.API && dotnet run"

echo Waiting 3 seconds for backend to initialize...
timeout /t 3 /nobreak > nul

echo Starting Frontend (Angular)...
start "TTADog Frontend" cmd /k "cd TtaDog.UI/TtaDog.UI && ng serve"

echo.
echo ========================================
echo    Application URLs:
echo    Backend:  https://localhost:7001
echo    Frontend: http://localhost:4200
echo ========================================
echo.
echo Both applications are starting...
echo Close this window when done.
echo.

pause
