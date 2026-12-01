prices: dict[str, float] = {
    "milk": 1.50,
    "eggs": 3.00,
    "bread": 2.25,
}
cart: list[str] = ["milk", "eggs", "milk"]
unique: set[str] = set(cart)
dims: tuple[int, int] = (30, 20)

print(len(cart), "items,", len(unique), "different")
print("Price of milk:", prices["milk"])
print("Price list total:", sum(prices.values()))
print("Has cheese?", "cheese" in prices)
print("Box size:", dims[0], "x", dims[1])
