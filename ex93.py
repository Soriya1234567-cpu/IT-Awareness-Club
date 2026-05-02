# Return the type of the input as a string.

def get_type(x):
    return type(x).__name__

print(get_type(42))