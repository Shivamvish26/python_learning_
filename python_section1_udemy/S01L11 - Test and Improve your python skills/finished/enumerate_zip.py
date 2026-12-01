names = ["Maya", "Leo"]
marks = [90, 75]

for i, name in enumerate(names, start=1):
    print(i, name)

for name, mark in zip(names, marks):
    print(name, mark)
