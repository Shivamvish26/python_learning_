colors = ["red", "green", "blue"]

print(colors[0], colors[-1])
print(colors[0:2])

colors[1] = "yellow"
colors.insert(0, "black")
last = colors.pop()
colors.sort()
print(colors)
print(last)
print(len(colors))
