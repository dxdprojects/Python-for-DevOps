# a = int(input("Enter the first number "))
# b = int(input("Enter the second number "))
# print(type(a))
# print("Multiplication :",(a * b))

env = input("Enter the environment ")
print("The environment is",env)

if env == "prod":
    print("Don't deploy on Friday")
elif env == "stage":
    print("take backup and test well")
else:
    print("Safe to deploy on any day")