# Format a price to 2 decimal places (e.g., "$19.99").

def format_price(price):
    return f"${price:.2f}"

print(format_price(19.99))