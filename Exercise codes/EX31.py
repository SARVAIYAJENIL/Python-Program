weight = float(input("Enter your weight in kilograms (kg): "))
height = float(input("Enter your height in meters (m): "))

if weight <= 0 or height <= 0:
    print("Invalid input. Weight and height must be greater than zero.")
else:
    bmi = weight / (height**2)

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25.0:
        category = "Normal"
    elif bmi < 30.0:
        category = "Overweight"
    else:
        category = "Obese"

    print(f"Your BMI is: {bmi:.2f}")
    print(f"Category: {category}")
