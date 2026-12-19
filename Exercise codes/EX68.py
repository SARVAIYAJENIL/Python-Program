# 68.create an outer function with a variable salary=25000 and access it inside a inner function.


def outer_function():
    salary = 25000

    def inner_function():
        print("salary is:", salary)

    inner_function()


outer_function()
