# to change the value of a specific item, refer to the index numberthislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
thislist = ["apple", "banana", "cherry"]
thislist[1] = "blaccurrent"
print(thislist)

# change the range of items values
thislist = ["apple", "banana", "cherry", "mango", "orange"]
thislist[1:3] = ["blaccurrent","papaya"]
print(thislist)

# If we insert more items than you replace, the new items will be inserted where you specified, and the remaining items will move accordingly
thislist = ["apple", "banana", "cherry"]
thislist[1:3] = ["blaccurrent","papaya"]
print(thislist)