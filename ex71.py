# Remove the first item from a list.

def remove_first_item(lst):
    if lst:
        lst.pop(0)
    return lst

print(remove_first_item([1, 2, 3]))