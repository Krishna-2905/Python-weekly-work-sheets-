file = open("../week 2/students.txt", "w")

file.write("Krishna\n")
file.write("Rahul\n")
file.write("Satya\n")
file.write("Kiran\n")
file.write("Ajay\n")

file.close()

file = open("../week 2/students.txt", "r")

students = file.readlines()

print("Student Names:")

for student in students:
    print(student.strip())

print("\nTotal Students:", len(students))

file.close()