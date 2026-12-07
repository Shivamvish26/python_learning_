# order listing from indexing number starts from 0 to 1
# List items are indexed and you can access them by referring to the index number

thisList=["apple", "banana", "cherry"]
print(thisList[0])
# apple

# negative indexing
# Negative indexing means start from the end
# -1 refers to the last item, -2 refers to the second last item etc.
thisList=["apple", "banana", "cherry"]
print(thisList[-1])
# cherry
print(thisList[-2])
# banana
print(thisList[-3])
# apple

# Range in indexing
# The search will start at index 2 (included) and end at index 5 (not included).
thisLists = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thisLists[2:5])
# cherry, orand, kiwi

# start value is not given
this = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(this[:5])
# ['apple', 'banana', 'cherry', 'orange', 'kiwi']

# end value is not given
this = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(this[1:])
# ['banana', 'cherry', 'orange', 'kiwi', 'melon', 'mango']

# rabge of negative indexing value
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[-4:-1])
# ['orange', 'kiwi', 'melon']

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[-1:-4:-1])

# check if the value is present in list or not
# To determine if a specified item is present in a list use the in keyword
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
if "cherry" in thislist:
    print("Yes, cherry is present in the list")