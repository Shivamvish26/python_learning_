carts = [
    [30.0, 20.0],
    [40.0, 35.5, 24.5],
    [],
]

for cart in carts:
    if len(cart) == 0:
        print("Cart is empty")
        continue

    total = 0
    for price in cart:
        total = total + price

    average = total / len(cart)

    if total >= 100:
        total = total * 0.9

    print(f"Total: {total:.2f}")
    print(f"Average: {average:.2f}")
