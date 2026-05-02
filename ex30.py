# Count how many times "e" appears in a string.

def count_e(s):
    count = 0
    for i in s:
        if i == "e":
            count += 1
    return count


print(count_e("Hello, World!"))
