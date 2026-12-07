scores = [88, -5, 72, 95, -1, 60]

for score in scores:
    # TODO: stop at -1 and skip other negative scores
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    else:
        grade = "F"
    print(f"Score {score} -> Grade {grade}")
