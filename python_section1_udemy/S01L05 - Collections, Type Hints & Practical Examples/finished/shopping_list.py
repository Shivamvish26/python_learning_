shopping = ["milk", "eggs", "bread"]
item_count = len(shopping)
unit_price = 2.50

shopping.append("cheese")
shopping.remove("bread")
total_cost = item_count * unit_price

print(shopping)
print("First item:", shopping[0])
print("Got milk?", "milk" in shopping)
print(f"Estimated cost: ${total_cost:.2f}")
