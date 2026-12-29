students = []

def add_student(name, marks):
    students.append({
        "name": name,
        "marks": marks
    })

def display_students():
    for student in students:
        print(student["name"], student["marks"])

def find_student(name):
    for student in students:
        if student["name"] == name:
            print(student)
            return

    print("Student not found")