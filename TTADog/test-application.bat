@echo off
title TTADog - Application Test
color 0B

echo.
echo ========================================
echo    TTADog - Testing Application
echo ========================================
echo.

echo Testing Backend API...
curl -s -o nul -w "Backend Status: %%{http_code}\n" https://localhost:7001/api/ImageGeneration/health

echo.
echo Testing Frontend...
curl -s -o nul -w "Frontend Status: %%{http_code}\n" http://localhost:4200

echo.
echo ========================================
echo    Application URLs:
echo    Backend:  https://localhost:7001
echo    Frontend: http://localhost:4200
echo    Swagger:  https://localhost:7001/swagger
echo ========================================
echo.

echo If both services show 200 status codes, your application is running successfully!
echo.
echo Press any key to exit...
pause > nul
