# Ensure the max_price has a default value of 100.

def check_price(price, max_price=100):
    return price <= max_price

print(check_price(50))