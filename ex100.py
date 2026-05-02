# Write a function that returns another function

def outer_function():
    def inner_function():
        return "Hello from the inner function!"
    return inner_function

my_function = outer_function()
print(my_function())