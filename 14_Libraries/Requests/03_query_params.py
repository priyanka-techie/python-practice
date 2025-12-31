import requests

url = "https://api.github.com/search/repositories"

params = {
    "q": "python",
    "sort": "stars",
    "order": "desc"
}

response = requests.get(url, params=params)
data = response.json()

print("Total repos found:", data["total_count"])
print("Top repo:", data["items"][0]["name"])
