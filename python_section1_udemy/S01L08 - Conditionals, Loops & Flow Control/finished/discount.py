age = 70
is_member = True
price = 100.0
print(f"Original price: ${price}")

if age >= 65 or age < 12:
    price *= 0.70
    print("Age discount applied: 30% off")

if is_member:
    price *= 0.90
    print("Member discount applied: extra 10% off")

print(f"Final price: ${price:.2f}")
