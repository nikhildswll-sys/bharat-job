import requests

token = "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"
headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json"
}

run_id = 42088330393
# Check check-suite
run_res = requests.get(f"https://api.github.com/repos/nikhildswll-sys/bharat-job/actions/runs/{run_id}", headers=headers).json()
check_suite_url = run_res.get("check_suite_url")
print("Check Suite URL:", check_suite_url)

cs_res = requests.get(check_suite_url, headers=headers).json()
print("Check Suite details:", cs_res)

# Also check check_runs
check_runs_url = f"https://api.github.com/repos/nikhildswll-sys/bharat-job/check-suites/{cs_res.get('id')}/check-runs"
cr_res = requests.get(check_runs_url, headers=headers).json()
print("Check Runs:", cr_res)
