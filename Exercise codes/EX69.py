# 69.create a program using the global keyword to change a student's marks.

marks = 65


def update_marks(current_marks):
    current_marks = 85
    print("Marks inside function:", current_marks)
    return current_marks


print("Marks before function call:", marks)
marks = update_marks(marks)
print("Marks after function call:", marks)
