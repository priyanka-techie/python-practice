import requests

url = "https://jsonplaceholder.typicode.com/posts"

payload = {
    "title": "Python Requests",
    "body": "Learning API handling",
    "userId": 1
}

response = requests.post(url, json=payload)

print(response.json())
