
# Student Report Card Program

# Store five students and their scores in a dictionary
students = {
    "Shivam": 95,
    "Rahul": 82,
    "Amit": 72,
    "Priya": 65,
    "Sneha": 45
}

# Initialize variables
total = 0
highest_score = 0
lowest_score = 100

# Print report card heading
print("=" * 55)
print("             STUDENT REPORT CARD")
print("=" * 55)

# Print table headings
print(f"{'Student Name':<20} {'Score':<10} {'Grade':<10}")
print("-" * 55)

# Loop through students dictionary
for name, score in students.items():

    # Assign letter grades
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

    # Calculate total score
    total += score

    # Find highest score
    if score > highest_score:
        highest_score = score

    # Find lowest score
    if score < lowest_score:
        lowest_score = score

    # Print student details
    print(f"{name:<20} {score:<10} {grade:<10}")

# Calculate class average
average = total / len(students)

# Print class summary
print("-" * 55)
print("              CLASS SUMMARY")
print("-" * 55)

print(f"Total Students : {len(students)}")
print(f"Class Average  : {average:.2f}")
print(f"Highest Score  : {highest_score}")
print(f"Lowest Score   : {lowest_score}")

print("=" * 55)
