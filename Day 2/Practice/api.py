import requests

url = "https://jsonplaceholder.typicode.com/todos/1"

response = requests.get(url=url)

# print(dir(response))

    
# print(response.json())

print(type(response.json()))

for i in response.json():
    print(f"{i} : {response.json()[i]}")

for key, value in response.json().items():
    if key == "completed":
        if value == False:
            print("The data is not completed")
    if key == "userId":
        if value in [1, 2, 3]:
            print("User Found")