import requests
import json

token = "YOUR_GITHUB_PAT_TOKEN"
headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json"
}

run_id = 42088330393
run_res = requests.get(f"https://api.github.com/repos/nikhildswll-sys/bharat-job/actions/runs/{run_id}", headers=headers).json()
for k, v in run_res.items():
    if k not in ["repository", "head_commit", "actor", "triggering_actor"]:
        print(f"{k}: {v}")
