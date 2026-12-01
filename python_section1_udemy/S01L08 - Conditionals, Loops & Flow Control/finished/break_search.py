names = ["Alice", "Bob", "Charlie", "Diana"]
target = "Charlie"

for name in names:
    print("Checking:", name)
    if name == target:
        print("Found!", target)
        break
