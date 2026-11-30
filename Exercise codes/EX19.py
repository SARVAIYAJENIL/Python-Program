# 19.write a program to create a water bill calculator.(if-elif-else ladder)
location1 = "Bhavnagar"
location2 = "Ahemdabad"
location3 = "Rajkot"
location4 = "Surat"
water = int(
    input(
        "Enter your usage of water in month: ",
    )
)
location = input(
    "Enter your Location: ",
)

if location == location1:
    print("Your Water Bill is: ", water * 5)
