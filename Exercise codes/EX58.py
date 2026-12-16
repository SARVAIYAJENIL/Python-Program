# find all numbers greater than 50 from the list(use filter()).

number = [10, 45, 50, 67, 65, 55, 90, 34, 0, -89, 100]


def greater(x):
    return x > 50


result = list(filter(greater, number))
print(result)
