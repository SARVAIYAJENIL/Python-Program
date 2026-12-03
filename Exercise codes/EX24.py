# 24.write a program to check wheather a number is a palindrome (if-else)


num = int(input("Enter a 3-digit number: "))

first_digit = num // 100
last_digit = num % 10

if first_digit == last_digit:
    print(f"{num} is a palindrome number.")
else:
    print(f"{num} is not a palindrome number.")
