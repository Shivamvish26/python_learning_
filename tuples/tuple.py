thistuple = ("apple", "banana", "cherry")
print(thistuple)

# tuples can be created without parentheses
thistuple = "apple" , "banana" , "cherry"
print(thistuple)

# tuple lengths
thistuple = ("apple", "banana", "cherry")
print(len(thistuple))

# type in tuple
thistuple = ("apple",)
print(type(thistuple))
# To create a tuple with only one item, you have to add a comma after the item, otherwise Python will not recognize it as a tuple.

# empty tuple
thistuple = ()
print(type(thistuple))

# tuple items - data types
# Tuple items can be of any data type:
tuple1 = ("apple", "banana", "cherry")
tuple2 = (1, 2, 3, 4)
tuple3 = (True, False)
print(tuple1)
print(tuple2)
print(tuple3)

# tuples used with muliple data types
tuple1 = ("abc", 34, True, 40, "male")
print(tuple1)