# 15.write a program to check weather a student qualifies for a scolership(marks above 85 and attendance above 90%).(if condition)
Marks = 85
Attendance = 90

marks_Student1 = int(input("Enter your Marks: "))
att_Student1 = float(input("Enter your Attendance: "))

if marks_Student1 > Marks and att_Student1 > Attendance:
    print("Your are qualifies for a scolership.")
else:
    print("Sorry.")
