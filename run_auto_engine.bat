@echo off
cd /d "D:\bharat-job"
title RozgarOne Autonomous Engine
echo Starting RozgarOne Autonomous Background Engine...
echo - Telegram posting: Every 15 minutes
echo - Scraper & Firebase Deploy: Every 60 minutes
echo.
python auto_engine.py
pause
