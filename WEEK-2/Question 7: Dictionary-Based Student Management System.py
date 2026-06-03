students = {
    "Krishna": {"marks": 95, "grade": "A"},
    "Rahul": {"marks": 88, "grade": "B"},
    "Satya": {"marks": 92, "grade": "A"},
    "Kiran": {"marks": 76, "grade": "C"},
    "Ajay": {"marks": 85, "grade": "B"}
}

print("Student Details:")

for name, details in students.items():
    print("Name:", name)
    print("Marks:", details["marks"])
    print("Grade:", details["grade"])
    print()

highest_student = max(students, key=lambda x: students[x]["marks"])

print("Student with Highest Marks:")
print("Name:", highest_student)
print("Marks:", students[highest_student]["marks"])
print("Grade:", students[highest_student]["grade"])
