# 25.write a program to check wheather a person can apply for A loan(age at least 21 and salary at least 25,000)(if-else)

person_age = int(input("Enter Your age: "))
person_salary = int(input("Enter your Salary: "))

if person_age <= 21 and person_salary <= 25000:
    print("Your not Eligibly for this loan. ")
else:
    print("thank you!")
