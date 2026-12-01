cart = [
    {"name": "Notebook", "price": 4.50, "quantity": 3},
    {"name": "Pen", "price": 1.20, "quantity": 5},
    {"name": "Lamp", "price": 18.00, "quantity": 1},
    {"name": "USB cable", "price": 6.00, "quantity": 0},
    {"name": "Backpack", "price": 32.50, "quantity": 2},
]

subtotal = 0

print(f"{'Item':<12}{'Price':>8}{'Qty':>5}{'Total':>10}")
print("-" * 35)

for item in cart:
    if item["quantity"] == 0:
        continue

    line_total = item["price"] * item["quantity"]
    note = ""
    if item["quantity"] >= 3:
        line_total = line_total * 0.90
        note = "  10% off"

    subtotal += line_total
    print(
        f"{item['name']:<12}{item['price']:>8.2f}"
        f"{item['quantity']:>5}{line_total:>10.2f}{note}"
    )

tax = subtotal * 0.08
grand_total = subtotal + tax

print("-" * 35)
print(f"{'Subtotal':<25}{subtotal:>10.2f}")
print(f"{'Tax (8%)':<25}{tax:>10.2f}")
print(f"{'Grand total':<25}{grand_total:>10.2f}")
