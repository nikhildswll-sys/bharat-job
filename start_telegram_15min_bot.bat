@echo off
title RozgarOne Telegram Auto-Poster (15 Min Interval)
echo ===================================================
echo RozgarOne 24/7 Telegram Channel Auto-Poster
echo Broadcasting live job notifications every 15 minutes
echo Channel: @rozgarone
echo Press Ctrl+C anytime to stop.
echo ===================================================
cd /d "%~dp0"
python telegram_poster.py --loop 15 --batch 1
pause
