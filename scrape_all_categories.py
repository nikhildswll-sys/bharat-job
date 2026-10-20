"""
Comprehensive Multi-Category Batch Scraper for Bharat Job Portal
Scrapes UPSC, SSC, Defence (Army/Navy/Air Force/Coast Guard), Railways,
Banking, Police, Teaching, State PSCs (BPSC, UPSSSC, RPSC, DSSSB, HSSC),
Results, Admit Cards, and Answer Keys.
"""

import os
import sys
import json
import time
from scraper.engine import BharatJobEngine
from scraper.config import CATEGORIES

TARGET_CATEGORIES = [
    ("upsc", 40),
    ("ssc", 40),
    ("railways", 40),
    ("navy", 30),
    ("airforce", 30),
    ("army", 30),
    ("coast_guard", 20),
    ("police", 35),
    ("paramilitary", 25),
    ("banking_ibps", 35),
    ("teaching", 35),
    ("bpsc", 30),
    ("upsssc", 30),
    ("rpsc", 30),
    ("delhi_dsssb", 30),
    ("haryana_hssc", 25),
    ("results", 35),
    ("admit_cards", 35),
    ("answer_keys", 35),
]

def main():
    print("=" * 70)
    print(">>> STARTING COMPREHENSIVE RECRUITMENT BATCH SCRAPER")
    print("=" * 70)

    # 8 workers for fast concurrent fetching
    engine = BharatJobEngine(max_workers=8, request_delay=0.2)
    
    total_new = 0
    start_time = time.time()

    for cat_key, limit in TARGET_CATEGORIES:
        if cat_key not in CATEGORIES:
            print(f"[-] Category {cat_key} not in CATEGORIES config, skipping.")
            continue
            
        print(f"\n>>> [SCRAPING] Category: {cat_key.upper()} (Target: up to {limit} posts)")
        try:
            results = engine.scrape_category(cat_key, limit=limit)
            print(f">>> [SUCCESS] {cat_key.upper()}: Processed {len(results)} posts.")
            total_new += len(results)
        except Exception as e:
            print(f"[-] [ERROR] Failed to scrape {cat_key}: {e}")

    print("\n" + "=" * 70)
    print(f"[*] Batch Scraping Complete! Total processed posts: {total_new}")
    print(f"[*] Time taken: {time.time() - start_time:.2f} seconds")
    print("=" * 70)

    # Rebuild Master Index and Stats
    engine.build_master_index()

if __name__ == "__main__":
    main()
