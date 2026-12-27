import requests
import json

user_name = input("Enter github username ")

api_url = f"https://api.github.com/users/{user_name}"

response = requests.get(url = api_url)

data = response.json()

print(f"Name: {data['name']}")
print(f"Public Repos: {data['public_repos']}")
print(f"Followers: {data['followers']}")
print(f"Location: {data['location']}")

with open("github_user.json", "w") as f:
    json.dump(data, f, indent=4)