import requests
import time

token = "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"
headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json"
}

run_id = 42090277913
for i in range(12):
    time.sleep(5)
    r = requests.get(f"https://api.github.com/repos/nikhildswll-sys/bharat-job/actions/runs/{run_id}", headers=headers).json()
    status = r.get("status")
    conclusion = r.get("conclusion")
    print(f"[{i*5}s] Status: {status} | Conclusion: {conclusion}")
    if status == "completed":
        break
