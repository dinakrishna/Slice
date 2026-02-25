@echo off
title SLICE // Voice Splitter & Cloner
color 0B

echo.
echo  ==========================================
echo    SLICE // Voice Splitter ^& Cloner
echo  ==========================================
echo.

if not exist "venv" goto createvenv
goto activatevenv

:createvenv
echo  [SETUP] Creating virtual environment with Python 3.11...
py -3.11 -m venv venv
if errorlevel 1 goto nopython
echo  [SETUP] Done.

:activatevenv
call venv\Scripts\activate.bat

pip show flask >nul 2>&1
if errorlevel 1 goto installdeps
goto startserver

:installdeps
echo.
echo  [SETUP] Installing dependencies (first time only)...
echo  [SETUP] TTS model ~2GB will auto-download on first use.
echo.
python -m pip install --upgrade pip
pip install flask flask-cors torch torchaudio TTS
if errorlevel 1 goto installerror

:startserver
if not exist "voices" mkdir voices
if not exist "outputs" mkdir outputs

echo.
echo  [OK] Starting server at http://localhost:5000
echo  [OK] Press Ctrl+C to stop
echo.

start /b cmd /c "timeout /t 4 /nobreak >nul && start http://localhost:5000"
python server.py
goto end

:nopython
echo.
echo  [ERROR] Python 3.11 not found!
echo  Download from: https://www.python.org/downloads/release/python-3119/
echo  Install python-3.11.9-amd64.exe then run this again.
echo.
pause
goto end

:installerror
echo.
echo  [ERROR] Dependency install failed.
echo  Try running manually: pip install flask flask-cors torch torchaudio TTS
echo.
pause

:end
pause
