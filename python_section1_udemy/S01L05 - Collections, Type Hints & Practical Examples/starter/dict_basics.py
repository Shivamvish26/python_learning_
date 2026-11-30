student = {"name": "Alice", "age": 21}

print(student["name"])
print(student.get("age"))
print(student.get("grade"))
print(student.get("grade", "not set"))

student["grade"] = "A"
student["age"] = 22
print(student)
print(student.keys())
print(student.values())
print("name" in student)
# Remove "age" with pop, then print the dict
