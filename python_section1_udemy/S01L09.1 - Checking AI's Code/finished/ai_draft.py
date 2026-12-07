# An example of code an AI tool might return
cart = [40.0, 35.5, 24.5]

total = 0
for price in cart:
    total = total + price

average = total / len(cart)

if total > 100:
    total = total * 0.9

total = total.round(2)

print(f"Total: {total:.2f}")
print(f"Average: {average:.2f}")
