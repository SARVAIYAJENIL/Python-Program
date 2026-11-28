# 16.write a program to check weather a number is a 3-digit number and it's last digit is 7.(if condition)

num = int(input("Enter a number: "))

if 100 <= abs(num) <= 999 and abs(num) % 10 == 7:
    print(f"{num} is a 3-digit number and its last digit is 7.")
else:
    print(f"{num} does not meet both conditions.")
