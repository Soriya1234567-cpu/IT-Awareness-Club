# Return the middle character of a string.

def middle_character(s):
    middle_index = len(s) // 2
    return s[middle_index]

print(middle_character("Hello, World!"))