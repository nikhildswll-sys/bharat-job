@echo off
title RozgarOne Background Auto-Sync
cd /d "d:\bharat-job"

:loop
echo [%date% %time%] Triggering cloud scraper and sync...
python "d:\bharat-job\scripts\trigger_cloud_dispatch.py"
echo [%date% %time%] Next sync in 10 minutes...
timeout /t 600 /nobreak >nul
goto loop
