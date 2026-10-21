import os

fpath = r"d:\bharat-job\auto_engine.py"
with open(fpath, "r", encoding="utf-8") as f:
    c = f.read()

target = '    code, stdout, stderr = run_cmd(f"{sys.executable} scrape_incremental.py")\n    log_and_print(f"[Scraper] Result code: {code}")'
insert = '''
    # Step 1b: Live Real Cricket & Market Data refresh
    log_and_print("[Live Feeds] Fetching live scores from Cricbuzz and Sensex data...")
    run_cmd(f"{sys.executable} scrape_real_cricket.py")
    run_cmd(f"{sys.executable} update_market_data.py")'''

if target in c:
    c = c.replace(target, target + insert)
    with open(fpath, "w", encoding="utf-8") as f:
        f.write(c)
    print("Successfully updated auto_engine.py!")
else:
    print("Target not found in auto_engine.py")
