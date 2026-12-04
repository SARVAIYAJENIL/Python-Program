# 30.create a calculator thats supports addition, subtraction, multiplication,division,,modulus and exponiation.(if-elif-else ladder)

# simple calculator

num1 = float(input("Enter the frist number: "))
num2 = float(input("Enter the second number: "))

print("1.Addition")
print("2.Subtraction")
print("3.Multiplication")
print("4.Division")

choice1 = "1"
choice2 = "2"
choice3 = "3"
choice4 = "4"

choice = input("Enter your choice: ")

if choice == choice1:
    addition = num1 + num2
    print("Addition = ", addition)
elif choice == choice2:
    subtraction = num1 - num2
    print("Subtraction = ", subtraction)
elif choice == choice3:
    multiplication = num1 * num2
    print("Multiplication  = ", multiplication)
elif choice == choice4:
    division = num1 / num2
    if num2 == 0:
        print("Error")
    print("Division = ", division)
else:
    print("Invalid Choice")
