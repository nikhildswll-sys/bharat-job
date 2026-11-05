import requests
import json

token = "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"
headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json"
}

run_id = 42088330393
# Fetch the run logs
r = requests.get(f"https://api.github.com/repos/nikhildswll-sys/bharat-job/actions/runs/{run_id}/logs", headers=headers)
print("Logs status:", r.status_code)
if r.status_code == 200:
    print("Logs content length:", len(r.content))
else:
    print("Logs response:", r.text)

# Check commit statuses
r2 = requests.get(f"https://api.github.com/repos/nikhildswll-sys/bharat-job/commits/30cddba02d5cb0c3782e9ec4f393d8371b0b4b2c/status", headers=headers)
print("Commit status:", r2.json())
