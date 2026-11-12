"""
RozgarOne Autonomous Background Engine
---------------------------------------
Runs continuously 24/7 on the local machine:
1. Every 15 minutes: Posts the next top verified job to Telegram (@rozgarone).
2. Every 60 minutes: Runs incremental scraping, Google News refresh, and deploys to Firebase Hosting.
3. Auto-syncs git repository with origin/main.
"""

import os
import sys
import time
import subprocess
import logging
from datetime import datetime

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
LOG_FILE = os.path.join(BASE_DIR, "auto_engine.log")

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

def log_and_print(msg):
    print(msg)
    logging.info(msg)

def run_cmd(cmd, cwd=BASE_DIR, timeout=300):
    try:
        res = subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True, timeout=timeout)
        return res.returncode, res.stdout, res.stderr
    except subprocess.TimeoutExpired:
        return -1, "", "Command timed out"
    except Exception as e:
        return -1, "", str(e)

def task_telegram_post():
    log_and_print("[Telegram] Running scheduled Telegram post (1 job)...")
    code, stdout, stderr = run_cmd(f"{sys.executable} telegram_poster.py --batch 1")
    if code == 0:
        log_and_print(f"[Telegram SUCCESS] {stdout.strip().splitlines()[-1] if stdout else 'OK'}")
    else:
        log_and_print(f"[Telegram ERROR] Exit {code}: {stderr.strip()}")

def task_scrape_and_deploy():
    log_and_print("[Scraper] Running scheduled portal scrape, Google News refresh & deploy...")
    # Step 1: Incremental scrape
    code, stdout, stderr = run_cmd(f"{sys.executable} scrape_incremental.py")
    log_and_print(f"[Scraper] Result code: {code}")
    # Step 1b: Live Real Cricket & Market Data refresh
    log_and_print("[Live Feeds] Fetching live scores from Cricbuzz and Sensex data...")
    run_cmd(f"{sys.executable} scrape_real_cricket.py")
    run_cmd(f"{sys.executable} update_market_data.py")
    # Step 1b: Live Real Cricket & Market Data refresh
    log_and_print("[Live Feeds] Fetching live scores from Cricbuzz and Sensex data...")
    run_cmd(f"{sys.executable} scrape_real_cricket.py")
    run_cmd(f"{sys.executable} update_market_data.py")
    # Step 1b: Live Real Cricket & Market Data refresh
    log_and_print("[Live Feeds] Fetching live scores from Cricbuzz and Sensex data...")
    run_cmd(f"{sys.executable} scrape_real_cricket.py")
    run_cmd(f"{sys.executable} update_market_data.py")
    # Step 1a: Sync 1-to-1 exact SarkariResult homepage sequence
    log_and_print("[Sarkari Sync] Synchronizing exact live order from SarkariResult...")
    run_cmd(f"{sys.executable} sync_sarkari_exact_order.py")
    # Step 1b: Live Market Data refresh
    log_and_print("[Live Feeds] Fetching live Sensex data...")
    run_cmd(f"{sys.executable} update_market_data.py")
    # Step 1c: Sync Daily Video Classes & Bulletins
    log_and_print("[Videos Sync] Synchronizing daily YouTube video classes & bulletins...")
    run_cmd(f"{sys.executable} scripts/sync_youtube_classes.py")

    # Step 2: Git commit & push (Cloudflare Pages auto-deploys upon push to main)
    run_cmd("git add -A")
    commit_code, _, _ = run_cmd('git commit -m "Auto: Update portal vacancies, live Google News, and Telegram history"')
    if commit_code == 0:
        run_cmd("git push origin main")
        log_and_print("[Git] Changes pushed to GitHub origin/main.")

def main():
    log_and_print("=====================================================")
    log_and_print("  ROZGARONE AUTONOMOUS ENGINE STARTED")
    log_and_print(f"  Working Dir: {BASE_DIR}")
    log_and_print(f"  Python: {sys.executable}")
    log_and_print("  Schedule: Telegram every 15 min | Portal & News every 60 min")
    log_and_print("=====================================================")

    last_telegram_time = 0
    last_scrape_time = 0

    # Interval configuration (in seconds)
    TELEGRAM_INTERVAL = 15 * 60  # 15 minutes
    SCRAPE_INTERVAL = 60 * 60    # 60 minutes

    while True:
        now = time.time()

        # Check Telegram
        if now - last_telegram_time >= TELEGRAM_INTERVAL:
            try:
                task_telegram_post()
            except Exception as e:
                log_and_print(f"[Telegram EXCEPTION] {e}")
            last_telegram_time = time.time()

        # Check Portal Scraper & Deploy
        if now - last_scrape_time >= SCRAPE_INTERVAL:
            try:
                task_scrape_and_deploy()
            except Exception as e:
                log_and_print(f"[Scraper EXCEPTION] {e}")
            last_scrape_time = time.time()

        # Sleep in small 30s increments
        time.sleep(30)

if __name__ == "__main__":
    main()
