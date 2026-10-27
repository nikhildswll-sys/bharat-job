"""
RozgarOne - Instant Cloud Sync Trigger
Triggers the GitHub Actions Auto Scraper & Portal Refresh workflow via API.
Starts scraping and deploys to Firebase Hosting within 2-5 seconds.
"""

import urllib.request
import json
import subprocess
import re
import sys

def get_token():
    try:
        res = subprocess.run(['git', '-C', 'd:/bharat-job', 'remote', 'get-url', 'origin'], capture_output=True, text=True)
        m = re.search(r'https://[^:]+:([^@]+)@', res.stdout)
        if m:
            return m.group(1)
    except Exception:
        pass
    return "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"

def trigger_dispatch():
    token = get_token()
    url = "https://api.github.com/repos/nikhildswll-sys/bharat-job/actions/workflows/auto_scraper.yml/dispatches"
    headers = {
        "User-Agent": "RozgarOneTrigger/1.0",
        "Accept": "application/vnd.github.v3+json",
        "Authorization": f"Bearer {token}"
    }
    data = json.dumps({"ref": "main"}).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            if resp.status in [200, 204]:
                print("[OK] Successfully triggered GitHub Actions Auto Scraper! Running in cloud now...")
                return True
            else:
                print(f"[!] Trigger response: {resp.status}")
                return False
    except Exception as e:
        print(f"[-] Trigger error: {e}")
        return False

if __name__ == "__main__":
    trigger_dispatch()
