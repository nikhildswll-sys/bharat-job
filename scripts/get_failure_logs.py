import requests
import sys

sys.stdout.reconfigure(encoding='utf-8')

token = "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"
headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json"
}

run_id = 42090277913
jobs_res = requests.get(f"https://api.github.com/repos/nikhildswll-sys/bharat-job/actions/runs/{run_id}/jobs", headers=headers).json()
for j in jobs_res.get("jobs", []):
    print("Job Name:", j["name"], "Conclusion:", j["conclusion"])
    for s in j.get("steps", []):
        print(f"  Step: {s['name']} -> {s.get('conclusion')}")

    # fetch logs
    log_res = requests.get(f"https://api.github.com/repos/nikhildswll-sys/bharat-job/actions/jobs/{j['id']}/logs", headers=headers)
    print("=== FAILED LOG OUTPUT ===")
    lines = log_res.text.split("\n")
    for l in lines[-40:]:
        print(l)
