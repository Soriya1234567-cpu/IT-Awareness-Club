# Takes a list of dictionaries (each dictionary has a name and price).

def calculate_total_price(items):
    total = 0
    for item in items:
        total += item['price']
    return total

items = [{'name': 'apple', 'price': 1.5}, {'name': 'banana', 'price': 0.75}]
print(calculate_total_price(items))