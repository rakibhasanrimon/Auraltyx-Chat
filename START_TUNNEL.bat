@echo off
title Auraltyx AI 100M - Internet Tunnel
cd /d "%~dp0"
echo ============================================================
echo  Auraltyx AI 100M - Internet API Tunnel
echo ============================================================
echo.
where cloudflared >nul 2>nul
if %errorlevel%==0 goto run
echo cloudflared is not installed yet. One-time setup:
echo.
echo  1. Open this page in your browser:
echo     https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads/
echo  2. Download the Windows version of cloudflared.
echo  3. Put cloudflared.exe in this same folder, OR install it so
echo     the "cloudflared" command works in Command Prompt.
echo  4. Run START_TUNNEL.bat again.
echo.
echo No account is needed for a free temporary tunnel URL.
echo The temporary URL changes every time you restart the tunnel.
echo For a permanent URL like api.yourdomain.com you need your own
echo domain and a named tunnel (see README).
echo.
pause
exit /b
:run
echo Starting the Auraltyx AI server in a new window...
start "Auraltyx AI 100M Server" cmd /k START.bat
echo Waiting for the server to load the model...
timeout /t 12 /nobreak >nul
echo.
echo Starting the secure tunnel. Your public API URL will appear
echo below, like: https://something.trycloudflare.com
echo.
echo Test it by opening:  YOUR-URL/health
echo API endpoint:        YOUR-URL/v1/chat/completions
echo.
echo Keep this window, the server window, and your PC ON.
echo The admin panel is NOT reachable through the tunnel.
echo Press Ctrl+C to stop the tunnel.
echo.
cloudflared tunnel --url http://localhost:8765
pause
