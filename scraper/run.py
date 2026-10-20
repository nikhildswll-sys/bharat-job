"""
Bharat Job Portal - Scraper CLI Runner
Usage:
  python scraper/run.py --category upsc --limit 50
  python scraper/run.py --category ssc --limit 50
  python scraper/run.py --category all --limit 15
  python scraper/run.py --build-index
"""

import sys
import os
import argparse

# Add parent directory to python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from scraper.config import CATEGORIES
from scraper.engine import BharatJobEngine

def main():
    parser = argparse.ArgumentParser(description="Bharat Job Portal Government Exam Scraper")
    parser.add_argument("--category", type=str, default="upsc", help="Category to scrape (upsc, ssc, army, navy, airforce, railways, results, admit_cards, all)")
    parser.add_argument("--limit", type=int, default=30, help="Max posts to scrape per category")
    parser.add_argument("--workers", type=int, default=6, help="Concurrent worker threads")
    parser.add_argument("--build-index", action="store_true", help="Only rebuild master index and stats")

    args = parser.parse_args()

    engine = BharatJobEngine(max_workers=args.workers)

    if args.build_index:
        engine.build_master_index()
        return

    cat_arg = args.category.lower()

    if cat_arg == "all":
        print(f"[*] Starting comprehensive scrape for all {len(CATEGORIES)} categories (limit: {args.limit} posts each)...")
        for key in CATEGORIES.keys():
            try:
                engine.scrape_category(key, limit=args.limit)
            except Exception as e:
                print(f"[-] Error in {key}: {e}")
        engine.build_master_index()
    elif cat_arg in CATEGORIES:
        engine.scrape_category(cat_arg, limit=args.limit)
        engine.build_master_index()
    else:
        print(f"[-] Category '{cat_arg}' not found. Available categories:")
        for k, v in CATEGORIES.items():
            print(f"  - {k} ({v['name']})")

if __name__ == "__main__":
    main()
