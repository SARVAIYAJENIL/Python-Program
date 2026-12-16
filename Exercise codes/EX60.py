# 60.use lambda function to find numbers less than 100.

number = [45, 120, 78, 45, 100, 120, 155]

less_then_100 = list(filter(lambda x: x < 100, number))

print(less_then_100)
