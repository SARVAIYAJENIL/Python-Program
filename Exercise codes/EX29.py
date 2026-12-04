# 29.create a salary calculator based on basic salary:
# -below 15,000:5%bonus
# -15,000-30,000:10% bonus
# -30,001-50,000:15% bonus
# -above 50,000:20% bonus
# (if-elif-else ladder)

basic_salary = float(input("Enter the basic salary: "))

if basic_salary < 0:
    print("Invalid input. Salary cannot be negative.")
elif basic_salary < 15000:
    bonus_rate = 0.05
elif basic_salary <= 30000:
    bonus_rate = 0.10
elif basic_salary <= 50000:
    bonus_rate = 0.15
else:
    bonus_rate = 0.20

if basic_salary >= 0:
    bonus = basic_salary * bonus_rate
    total_salary = basic_salary + bonus

    print(f"Basic Salary : {basic_salary:.2f}")
    print(f"Bonus ({bonus_rate * 100:.0f}%) : {bonus:.2f}")
    print(f"Total Salary : {total_salary:.2f}")
