students = []

def add_student(name, marks):
    students.append({
        "name": name,
        "marks": marks
    })

def display_students():
    for student in students:
        print(student["name"], student["marks"])