thistuple = ("apple", "banana", "cherry")
print(thistuple[1])
# note : that the first index always starts at 0.

# negative indexing
thistuple = ("apple", "banana", "cherry")
print(thistuple[-1])

# range in tuples indexing
thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[2:5])
# ('cherry, "orange", "kiwi")

thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[:5])
# ("apple", "banana", "cherry", "orange", "kiwi")

thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[2:])
# ("cherry", "orange", "kiwi", "melon", "mango")

# range in negative indexing
thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[-4:-1])
# ("orange", "kiwi", "melon")

# check if the items exists
thistuple = "apple", "banana", "cherry"
if  "apple" in thistuple:
    print("Yes, 'apple' is in the tuple list")
else:
    print("No, 'apple' is not in the tuple list")   
