# Swap the case of a string (Upper to lower and vice versa).

def swap_case(s):
    swapped_string = ""
    for i in s:
        if i.isupper():
            swapped_string += i.lower()
        else:
            swapped_string += i.upper()
    return swapped_string

print(swap_case("Hello, World!"))