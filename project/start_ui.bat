@echo off
REM Simple batch script to start the FBME UI on Windows

echo ============================================================
echo FBME Web UI Launcher
echo ============================================================
echo.

cd /d %~dp0
python ui\app.py

pause


