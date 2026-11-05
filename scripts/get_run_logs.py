import requests

token = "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"
headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json"
}

run_id = 42088330393
run_res = requests.get(f"https://api.github.com/repos/nikhildswll-sys/bharat-job/actions/runs/{run_id}", headers=headers).json()
print("Run Status:", run_res.get("status"))
print("Run Conclusion:", run_res.get("conclusion"))
print("Run event:", run_res.get("event"))
print("Head commit message:", run_res.get("head_commit", {}).get("message"))
print("Jobs URL:", run_res.get("jobs_url"))
jobs_res = requests.get(run_res.get("jobs_url"), headers=headers).json()
print("Jobs count:", jobs_res.get("total_count"))
if "message" in jobs_res:
    print("API Message:", jobs_res["message"])
