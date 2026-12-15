x = "apple", "cherry", "banana"
y = list(x)
print(y)
# converting the above tuple intoa list using the list().

# changing the place i.e is tuple value
y[1] = "kiwi"
print(y)
# ['apple', 'kiwi', 'banana']

# add the item into the list
y.append("orange")
print(y)
# add the item at the last of the list

# add tuple in tuple
y = ("pineapple",)
x += y
print(x)

# we cannot remove the tuple frm the list
z = ("apple", "banana", "cherry")
w = list(z)
w.remove("apple")
z = tuple(w)
print(z)

c = ("apple", "banana", "cherry")
del c
print(c)
# #this will raise an error because the tuple no longer exists

    