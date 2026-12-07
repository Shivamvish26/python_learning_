fruits = ["apple", "mango", "banana", "cherry"]
newlist = []

for x in fruits:
    if "a" in x:
        newlist.append(x)
print(newlist)        

# line of a code with comprehension

newlist = [x for x in fruits if "r" in x]
print(newlist)

# condition value when it becomes true
newlist = [x for x in fruits if x != "apple"]
print(newlist)

# range
newlist = [ x for x in range(10)]
print(newlist)

# same example with condition
newlist = [x for x in range(10) if x < 5]
print(newlist)

fruits = ["apple", "banana", "cherry"]
newlist = ['apple' for x in fruits]
print(newlist)