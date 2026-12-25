# for i in range(3):
#     env = input("Enter the environment ")
#     print("The environment is",env)

#     if env == "prod":
#         print("Don't deploy on Friday")
#     elif env == "stage":
#         print("take backup and test well")
#     else:
#         print("Safe to deploy on any day")

# for i in range(1, 11):
#     print(i)


# for i in range (1, 21, 2): #final parameter is for increment, decrement
#     print(i)

# a = int(input("Enter the number "))
# for i in range(1, 11):
#     # print(a,"x",i,"=",a * i)
#     print(f"{a} x {i} = {a * i}")

choice = input("Enter the choice (press q to quit) ")

while choice != "q":
    print(f"Your choice is {choice}")
    choice = input("Enter the choice (press q to quit) ")