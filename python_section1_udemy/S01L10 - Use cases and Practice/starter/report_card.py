students = {
    "Asha": 92,
    "Ben": 78,
    "Chitra": 85,
    "Dev": 64,
    "Esha": 47,
}

total = 0
highest_name = ""
highest_score = -1
lowest_name = ""
lowest_score = 101

print(f"{'Name':<10}{'Score':>7}{'Grade':>7}")
print("-" * 24)

for name, score in students.items():
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"

    print(f"{name:<10}{score:>7}{grade:>7}")

    total += score
    if score > highest_score:
        highest_score = score
        highest_name = name
    if score < lowest_score:
        lowest_score = score
        lowest_name = name

average = total / len(students)

print("-" * 24)
print(f"Class average: {average:.1f}")
print(f"Highest: {highest_name} ({highest_score})")
print(f"Lowest: {lowest_name} ({lowest_score})")
