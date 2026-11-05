import requests
import json

token = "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"
headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json"
}

r = requests.get("https://api.github.com/repos/nikhildswll-sys/bharat-job/actions/runs?per_page=6", headers=headers)
data = r.json()

for run in data.get("workflow_runs", []):
    run_id = run["id"]
    name = run["name"]
    status = run["status"]
    conclusion = run["conclusion"]
    print(f"Run ID: {run_id} | Name: {name} | Status: {status} | Conclusion: {conclusion}")
    
    # Check failed jobs in this run
    if conclusion == "failure":
        jobs_res = requests.get(f"https://api.github.com/repos/nikhildswll-sys/bharat-job/actions/runs/{run_id}/jobs", headers=headers)
        jobs_data = jobs_res.json()
        for job in jobs_data.get("jobs", []):
            print(f"  Job: {job['name']} -> {job['conclusion']}")
            for step in job.get("steps", []):
                if step.get("conclusion") == "failure":
                    print(f"    Failed Step: {step['name']}")
