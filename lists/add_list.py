# inserts items with using the insert() keyword

thislist = ["apple", "banana", "cherry"]
print(thislist)
thislist.insert(3, "watermelon")
print(thislist)

# append
thislist = ["apple", "banana", "cherry"]
thislist.append("mango")
print(thislist)

# extend list
thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
print(thislist)

# can we add the any iterable objects in tuples, sets & dic?
# yes we can
thislist = ["apple", "banana", "cherry"]
tropical = ("mango", "pineapple", "papaya")
thislist.extend(tropical)
print(thislist)

# trace the output
mylist = ["apple", "banana", "cherry"]
mylist[1:2] = ["kiwi", "mango"]
print(mylist[2])