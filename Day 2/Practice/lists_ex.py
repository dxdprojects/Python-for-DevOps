# a = [1, 2, 3, 4, 5, "Hi", True, False, 10.8]
# a.append("Hello")
# print(type(a))
# print(a)

clouds = list()
clouds.append("AWS")
clouds.append("Azure")
clouds.append("GCP")
clouds.append("Digital Ocean")
clouds.append("Oracle")
clouds.append("Alibaba")
# print(type(clouds))
# print(clouds)
# print(f"The world leader for cloud provider is : {clouds[0]}")
# print(f"Number of cloud service {len(clouds)}")
# print("Last element of list is", clouds[-1])

# print(dir(clouds))
# print(clouds.count.__doc__)

for cloud in clouds:
    if cloud == "AWS":
        print("Market leader in cloud")
    elif cloud == "Azure" or cloud == "GCP":
        print("Right behind AWS")
    else:
        print("Others")