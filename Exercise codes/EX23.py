# 23.write a program to check the password verification.(while loop)

password = "notyou"
Enter_password = input("Enter your Password: ")

while Enter_password != password:
    print("Wrong Password, try again.")
    Enter_password = input("Enterr your Password: ")

print("your Password is correct.")
