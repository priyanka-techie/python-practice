import requests

url = "https://api.github.com/users/does_not_exist_123"

try:
    response = requests.get(url)
    response.raise_for_status()
    print(response.json())
except requests.exceptions.HTTPError:
    print("HTTP Error occurred")
except requests.exceptions.RequestException:
    print("Request failed")
