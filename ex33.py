# Check if a string ends with ".".

def ends_with_period(s):
    if s[-1] == ".":
        return True
    return False

print(ends_with_period("Hello, World."))