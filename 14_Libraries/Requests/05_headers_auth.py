
import requests

url = "https://api.github.com/users/octocat"

headers = {
    "User-Agent": "Python-App"
}

response = requests.get(url, headers=headers)
data = response.json()

print("Name:", data["name"])
