@echo off
title Auraltyx AI 100M - Internet Tunnel (Serveo)
cd /d "%~dp0"
echo ============================================================
echo  Auraltyx AI 100M - Internet API Tunnel (Serveo)
echo  Developer: Rakib Hasan Rimon
echo ============================================================
echo.
echo Keep the START server window open first.
echo A public https link will appear below.
echo Keep this window open. Press Ctrl+C to stop the tunnel.
echo.
ssh -o StrictHostKeyChecking=no -o ServerAliveInterval=30 -R 80:127.0.0.1:8765 serveo.net
echo.
echo Tunnel stopped.
pause
