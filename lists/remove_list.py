thislist = ["apple", "banana", "cherry"]
thislist.remove("banana")
print(thislist)
# ['apple', 'cherry']

# removing through indexing value
thislist = ["apple", "banana", "cherry"]
thislist.pop(0)
print(thislist)
# ['banana', 'cherry']

# without index pop it removes the last index
thislist = ["apple", "banana", "cherry"]
thislist.pop()
print(thislist)
# ['apple', 'banana']

# del() it alsp remove the specified index and also delete the list completely
thislist = ["apple", "banana", "cherry"]
del thislist[0]
print(thislist)
# ['banana', 'cherry']

thislist = ["apple", "banana", "cherry"]
del thislist

# clear => it empty the list
thislist = ["apple", "banana", "cherry"]
thislist.clear()
print(thislist)