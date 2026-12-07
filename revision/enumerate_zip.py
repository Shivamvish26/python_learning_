names = ["Maya", "Jaya"]
marks = [90, 80]

# to know the position use emumerate 
for i, names in enumerate(names, start=1):
    print(i, names)

# zip to list to join
for names, marks in zip(names, marks):
    print(names, marks)