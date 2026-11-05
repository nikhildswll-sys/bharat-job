import requests
import time

token = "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"
headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json"
}

# Trigger workflow dispatch
print("Triggering workflow dispatch for private_jobs_sync.yml...")
dispatch_url = "https://api.github.com/repos/nikhildswll-sys/bharat-job/actions/workflows/private_jobs_sync.yml/dispatches"
res = requests.post(dispatch_url, headers=headers, json={"ref": "main"})
print("Dispatch response status:", res.status_code)

if res.status_code in [200, 204]:
    print("Successfully dispatched! Waiting 10 seconds for run to initialize...")
    time.sleep(10)
    
    runs_res = requests.get("https://api.github.com/repos/nikhildswll-sys/bharat-job/actions/workflows/private_jobs_sync.yml/runs?per_page=3", headers=headers).json()
    for r in runs_res.get("workflow_runs", []):
        print(f"Run ID: {r['id']} | Event: {r['event']} | Status: {r['status']} | Conclusion: {r['conclusion']} | URL: {r['html_url']}")
