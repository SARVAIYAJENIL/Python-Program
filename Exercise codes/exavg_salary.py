# 14.write a program to check weather a person's monthly income is greater than the avergae income of three given people.(if condition)

person1 = 2000
person2 = 3000
person3 = 5000

person4 = float(input("Enter your salary: "))

avg_salary = (person1 + person2 + person2) / 3

if person4 >= avg_salary:
    print("your income is greater then the average than of three person")
else:
    print("your income is not greater then the average than of three person")
