# find all numbers divisible by 5(use filter()).

number = [5, 11, 20, 21, 37, 55, 100, 71]


def divisible(X):
    X = X % 5 == 0

    return X


result = list(filter(divisible, number))
print(result)
