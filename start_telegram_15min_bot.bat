@echo off
title RozgarOne Telegram Auto-Poster (15 Min Interval + 10 Min Alert Spacing)
echo ================================================================
echo RozgarOne 24/7 Telegram Channel Auto-Poster & Deadline Alert Bot
echo Broadcasting live job notifications and urgent closing alerts
echo Channel: @rozgarone ^| Bot: @Rozgaronebot
echo Multiple closing alerts spaced by 10 minutes gap
echo Press Ctrl+C anytime to stop.
echo ================================================================
cd /d "%~dp0"
python telegram_poster.py --loop 15 --batch 1 --gap-minutes 10
pause
