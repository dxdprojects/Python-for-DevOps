def sum_of_num(num1, num2):
    print(f"sum of the 2 numbers: {num1 + num2}")

env = input("Enter the environment ")
print("The environment is",env)

if env == "prod":
    sum_of_num(2, 5)
