students = [
    {"name": "Maya", "score": 85},
    {"name": "Ravi", "score": 72},
    {"name": "Zoe", "score": 91},
]

for position, student in enumerate(students, start=1):
    print(position, student["name"])
