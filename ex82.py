# Convert a string to an integer.

def string_to_int(s):
    try:
        return int(s)
    except ValueError:
        return None

print(string_to_int("123"))