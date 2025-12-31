import requests

url = "https://api.github.com/users/octocat"

response = requests.get(url)
data = response.json()

print("Username:", data["login"])
print("Public repos:", data["public_repos"])
print("Followers:", data["followers"])
