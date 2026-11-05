import requests
import sys

sys.stdout.reconfigure(encoding='utf-8')

token = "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"
headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json"
}

sha = "4187d9da96408541e496650f048133f0f74b587e"
res = requests.get(f"https://api.github.com/repos/nikhildswll-sys/bharat-job/commits/{sha}/check-runs", headers=headers).json()
for cr in res.get("check_runs", []):
    print("Check Run:", cr.get("name"), "Status:", cr.get("status"), "Conclusion:", cr.get("conclusion"))
    print("  Title:", cr.get("output", {}).get("title"))
    print("  Summary:", cr.get("output", {}).get("summary"))
    if cr.get("output", {}).get("annotations_url"):
        ann_res = requests.get(cr["output"]["annotations_url"], headers=headers).json()
        print("  Annotations:", ann_res)
