import requests

api_url = "https://v2.jokeapi.dev/joke/Programming?type=twopart&safe-mode"
headers = {"Accept": "application/json"}

def get_joke():
    response = requests.get(url=api_url, headers=headers)
    return response.json()['setup'] + "\n" + response.json()['delivery']

print(get_joke())