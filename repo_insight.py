import requests
import json

# GitHub repository details
owner = "torvalds"
repo = "linux"

# GitHub API URL
url = f"https://api.github.com/repos/{owner}/{repo}"

response = requests.get(url)
data = response.json()

# Extract repository details
repo_name = data["name"]
stars = data["stargazers_count"]
forks = data["forks_count"]
issues = data["open_issues_count"]

report = f"""
Repository: {repo_name}
Stars: {stars}
Forks: {forks}
Open Issues: {issues}
"""

print(report)

# Save report
with open("report.txt", "w") as file:
    file.write(report)