import sys
import requests
import json
import csv

username = sys.argv[1] if len(sys.argv) > 1 else "torvalds"
response = requests.get(f"https://api.github.com/users/{username}", timeout=10)

if response.status_code == 404:
    print(f"GitHub user '{username}' was not found.")
    raise SystemExit(1)

response.raise_for_status()
profile = response.json()

print(f"Name: {profile.get('name') or username}")
print(f"Public repositories: {profile['public_repos']}")
print(f"Profile: {profile['html_url']}")

repos_response = requests.get(
    f"https://api.github.com/users/{username}/repos",
    params={"sort": "updated", "per_page": 5},
    timeout=10,
)
repos_response.raise_for_status()
repositories = repos_response.json()

print("\nRecently updated repositories:")
for repo in repositories:
    language = repo.get("language") or "Unknown"
    print(f"- {repo['name']} | {repo['stargazers_count']} stars | {language}")

with open("github_profile.json", "w", encoding="utf-8") as file:
    json.dump(profile, file, indent=2)

with open("repositories.json", "w", encoding="utf-8") as file:
    json.dump(repositories, file, indent=2)

fields = ["name", "html_url", "stargazers_count", "language"]

with open("repositories.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    for repo in repositories:
        writer.writerow({field: repo.get(field) for field in fields})