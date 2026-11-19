import requests

token = "YOUR_GITHUB_PAT_TOKEN"
headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json"
}

wf_res = requests.get("https://api.github.com/repos/nikhildswll-sys/bharat-job/actions/workflows/408476211", headers=headers).json()
print("Workflow details:", wf_res)
