import requests

response = requests.get("https://api.github.com", timeout=10)
response.raise_for_status()

data = response.json()
print("GitHub API endpoints:")
for name in sorted(data):
    print(name)