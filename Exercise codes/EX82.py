# 82.create a list of 10 numbers and select 4 random numbers using choices().

import random

# Create a list of 10 numbers
numbers = [12, 25, 38, 44, 57, 63, 71, 84, 92, 105]

# Select 4 random numbers (with replacement)
selected = random.choices(numbers, k=4)

print("Original list:", numbers)
print("Selected 4 numbers:", selected)
