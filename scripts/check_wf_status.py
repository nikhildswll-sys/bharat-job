import requests
import json

token = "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"
headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json"
}

# List all workflows
wf_res = requests.get("https://api.github.com/repos/nikhildswll-sys/bharat-job/actions/workflows", headers=headers).json()
for wf in wf_res.get("workflows", []):
    print(f"ID: {wf['id']} | Name: {wf['name']} | Path: {wf['path']} | State: {wf['state']}")

# Check runs for private_jobs_sync.yml
runs_res = requests.get("https://api.github.com/repos/nikhildswll-sys/bharat-job/actions/workflows/private_jobs_sync.yml/runs", headers=headers).json()
print("Total runs for private_jobs_sync.yml:", runs_res.get("total_count"))
for r in runs_res.get("workflow_runs", []):
    print(f"Run ID: {r['id']} | Event: {r['event']} | Conclusion: {r['conclusion']} | URL: {r['html_url']}")
