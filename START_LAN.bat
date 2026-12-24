@echo off
title Auraltyx AI 100M LAN Mode
cd /d "%~dp0"
echo Starting Auraltyx AI 100M in LAN mode (same Wi-Fi only)...
set AURALTYX_LAN=1
where py >nul 2>nul
if %errorlevel%==0 (set PY=py -3) else (set PY=python)
%PY% -c "import numpy" >nul 2>nul
if %errorlevel%==0 goto run
echo First time setup: installing NumPy (small download, needs internet once)...
%PY% -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install numpy
:run
if exist .venv\Scripts\python.exe (.venv\Scripts\python.exe app\server.py) else (%PY% app\server.py)
pause
