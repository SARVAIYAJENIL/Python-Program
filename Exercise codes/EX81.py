# 81.create a list of 5 student names and use shuffle() to randomly change thier order.

import random

# Create a list of 5 student names
students = ["Aarav", "Diya", "Rohan", "Priya", "Kabir"]

print("Original order:", students)

# Shuffle the list in place
random.shuffle(students)

print("Shuffled order:", students)
