# loops through a list

thislist = ["banana", "apple"]
for x in thislist:
    print(x)

#looping through the index number
thislist = ["banana", "apple", "cherry"]
for i in range(len(thislist)):
    print(thislist[i])

# using the while loop using the list
thislist = ["banana", "apple", "cherry"]
i = 0
while i < len(thislist):
    print(thislist[i])
    i = i + 1