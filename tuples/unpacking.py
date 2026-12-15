# unpacing the tuple
fruits = ("apple", "banana", "cherry")
( apple, banana, cherry) = fruits

print(fruits)
print(apple)
print(banana)
print(cherry)


# example
(x, y, z) = fruits
print(y)

# using the astrik symbol
fruit = ('apple', 'banana', 'cherry', 'mango')
(x, *y, z) = fruit
print(y)