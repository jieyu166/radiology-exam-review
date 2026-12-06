@echo off
powershell.exe -NoProfile -File "%~dp0scripts\start_image_asset_manager.ps1"
if errorlevel 1 pause
