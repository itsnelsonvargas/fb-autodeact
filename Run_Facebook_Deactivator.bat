@echo off
title Facebook Deactivator Launcher
color 0A

echo Starting Facebook Deactivator GUI...
echo.

:: Check if Python is installed
where python >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo Python is not installed or not in PATH.
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    echo.
    pause
    exit /b 1
)

:: Run the GUI application
cd /d "%~dp0"
python facebook_deactivator_gui.py

:: If there was an error, show it
if %ERRORLEVEL% neq 0 (
    echo.
    echo An error occurred while running the application.
    pause
)

exit /b 0