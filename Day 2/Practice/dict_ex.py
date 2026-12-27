info = {
    "name" : "Deep",
    "town" : "Taherpur",
    "age" : 23,
    "favourites" : ["programming", "gym", "reading", "myself"],
    "married" : False
}

# print("Town: ", info["town"])
# print(f"Age: {info['age']}")
# print(f"Name is: {info.get('names', 'Not Found')}")

info.update({"learning": "DevOps"})
# print(info)

# for i in info:
#     print(f"{i} : {info[i]}")

# for key,value in info.items():
#     print(key, value)

print(info.items())
