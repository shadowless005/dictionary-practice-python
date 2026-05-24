students = {
    "Alice": 85,
    "Bob": 90,
    "Charlie": 78,
    "Diana": 95
}

for student, grade in students.items():
    if grade >= 90:
        print(f"{student} has an A grade.")
    elif grade >= 80:
        print(f"{student} has a B grade.")
    elif grade >= 70:
        print(f"{student} has a C grade.")
    else:
        print(f"{student} has a D grade.")