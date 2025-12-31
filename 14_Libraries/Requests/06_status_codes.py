import requests

url = "https://api.github.com/users/octocat"
response = requests.get(url)

print("Status code:", response.status_code)

if response.status_code == 200:
    print("Success!")
elif response.status_code == 404:
    print("Not Found")
else:
    print("Something went wrong")
