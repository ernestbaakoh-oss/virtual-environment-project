import requests

response = requests.get("https://api.github.com", timeout=10)
response.raise_for_status()
print("GitHub API status:", response.status_code)