@echo off
setlocal
cd /d "%~dp0"
title Build My Finance Desktop App

where py >nul 2>nul
if errorlevel 1 (
  echo Python was not found. Install Python 3.11 or newer first.
  pause
  exit /b 1
)

if not exist .venv (
  py -3 -m venv .venv
  if errorlevel 1 goto failed
)
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
if errorlevel 1 goto failed

python -m PyInstaller --noconfirm --clean --windowed --onefile --name "MyFinance" --collect-all webview --add-data "templates;templates" --add-data "static;static" desktop_app.py
if errorlevel 1 goto failed

echo.
echo BUILD COMPLETE!
echo Your app is here: dist\MyFinance.exe
echo Copy MyFinance.exe to Desktop or make a shortcut.
pause
exit /b 0

:failed
echo.
echo BUILD FAILED. Check the error messages above.
pause
exit /b 1
