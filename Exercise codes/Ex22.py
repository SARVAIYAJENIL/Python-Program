# 22.write a progrm to check the two numbers are equal or not.(if-else)

num1 = int(input("Enter the two digit number: "))
num2 = int(input("Enter the two digit number: "))
if (10 <= num1 <= 99) and (10 <= num2 <= 99):
    if num1 == num2:
        print("Both number are equal")
    else:
        print("Both number are not equal")
else:
    print("Invaild Input! Enter the valid number from 1-99")
