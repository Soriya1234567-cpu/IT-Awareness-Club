# Return the second item in a list.

def second_item(lst):
    if len(lst) >= 2:
        return lst[1]
    else:
        return None
    
print(second_item([1, 2, 3]))