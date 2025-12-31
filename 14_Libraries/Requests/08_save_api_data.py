import requests
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(BASE_DIR, "posts.json")

url = "https://jsonplaceholder.typicode.com/posts"
data = requests.get(url).json()

with open(file_path, "w") as f:
    json.dump(data, f, indent=4)

print("Data saved to posts.json")
