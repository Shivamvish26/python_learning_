
# Online Shopping Cart & Receipt Generator

# Store shopping cart items in a dictionary\
# Nested Dictionary
cart = {
    "Laptop": {"price": 50000, "quantity": 1},
    "Mouse": {"price": 500, "quantity": 2},
    "Keyboard": {"price": 1500, "quantity": 1},
    "Headphones": {"price": 2000, "quantity": 2}
}

# Initialize variables
subtotal = 0
total_quantity = 0

# Print receipt heading
print("=" * 65)
print("                 ONLINE STORE RECEIPT")
print("=" * 65)

# Print table headings
print(f"{'Item':<18} {'Price':<12} {'Quantity':<12} {'Total':<12}")
print("-" * 65)

# Calculate item totals and subtotal
for item, details in cart.items():

    price = details["price"]
    quantity = details["quantity"]

    item_total = price * quantity

    subtotal += item_total
    total_quantity += quantity

    # Print item details
    print(f"{item:<18} {price:<12.2f} {quantity:<12} {item_total:<12.2f}")

# Apply discount based on total quantity
if total_quantity >= 3 and total_quantity <= 5:
    discount_rate = 5
elif total_quantity >= 6 and total_quantity <= 10:
    discount_rate = 10
elif total_quantity > 10:
    discount_rate = 15
else:
    discount_rate = 0

# Calculate discount amount
discount = subtotal * discount_rate / 100

# Calculate amount after discount
discounted_total = subtotal - discount

# Calculate tax
tax_rate = 18
tax = discounted_total * tax_rate / 100

# Calculate final amount
final_total = discounted_total + tax

# Print receipt summary
print("-" * 65)
print("                    BILL SUMMARY")
print("-" * 65)

print(f"{'Total Items':<30}: {total_quantity}")
print(f"{'Subtotal':<30}: Rs. {subtotal:.2f}")
print(f"{'Discount Rate':<30}: {discount_rate}%")
print(f"{'Discount Amount':<30}: Rs. {discount:.2f}")
print(f"{'Amount After Discount':<30}: Rs. {discounted_total:.2f}")
print(f"{'Tax Rate':<30}: {tax_rate}%")
print(f"{'Tax Amount':<30}: Rs. {tax:.2f}")

print("=" * 65)
print(f"{'FINAL AMOUNT':<30}: Rs. {final_total:.2f}")
print("=" * 65)

print("             Thank you for shopping!")
print("=" * 65)
