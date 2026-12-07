colors = ["red", "green", "blue"]

print(colors[0], colors[-1])
print(colors[0:2])

colors[1] = "yellow"
colors.insert(0, "black")
last = colors.pop()
# Sort the colors, then print them
print(last)
print(len(colors))
