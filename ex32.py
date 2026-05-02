# Check if a string starts with "Hello".

def starts_with_hello(s):
    if s[0:5] == "Hello":
        return True
    return False

print(starts_with_hello("Hello, World!"))