import urllib.request
import json
import time

token = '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'
url = 'https://api.github.com/repos/nikhildswll-sys/bharat-job/actions/runs?per_page=3'

req = urllib.request.Request(url)
req.add_header('Authorization', f'Bearer {token}')
req.add_header('User-Agent', 'DeployCheck')

try:
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode('utf-8'))
        for r in data.get('workflow_runs', []):
            print(f"{r['name']} | Status: {r['status']} | Conclusion: {r['conclusion']} | Head: {r['head_commit']['message'][:40]}")
except Exception as err:
    print('Error:', err)
