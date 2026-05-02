# Calculate the total bill (amount + 15% tip).

def calculate_total_bill(amount):
    tip = amount * 0.15
    return amount + tip

print(calculate_total_bill(100))