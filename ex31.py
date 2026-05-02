# Replace all spaces in a string with underscores.

def replace_spaces(s):
    replace_spaces = ""
    for i in s:
        if i == " ":
            replace_spaces += "_"
        else:
            replace_spaces += i
    return replace_spaces
    

print(replace_spaces("Hello, World!"))