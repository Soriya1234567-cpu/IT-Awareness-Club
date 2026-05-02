# Return the index of a specific element.

def index_of_element(lst, element):
    try:
        return lst.index(element)
    except ValueError:
        return -1

print(index_of_element([1, 2, 3 ,4 ,5], 5))