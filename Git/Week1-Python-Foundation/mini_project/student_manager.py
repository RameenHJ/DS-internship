students = []
{
    "id": "101",
    "name": "Rameen",
    "grade": "A"
}

students = [
    {"id": "101", "name": "Ali", "grade": "A"},
    {"id": "102", "name": "Sara", "grade": "B"}
]

def add_student():
    student_id = input("Enter ID: ")
    name = input("Enter Name: ")
    grade = input("Enter Grade: ")

    student = {
        "id": student_id,
        "name": name,
        "grade": grade
    }

    students.append(student)

    print("Student added successfully!")

def view_students():
    if len(students) == 0:
        print("No students found.")
        return

    for student in students:
        print(student)

def search_student():
    search_id = input("Enter student ID: ")

    for student in students:
        if student["id"] == search_id:
            print(student)
            return

    print("Student not found.")

def search_student():
    name = input("Enter name: ")

    for student in students:
        if student["name"].lower() == name.lower():
            print(student)
            return

    print("Student not found.")

def update_student():
    student_id = input("Enter ID to update: ")

    for student in students:
        if student["id"] == student_id:

            new_name = input("Enter new name: ")
            new_grade = input("Enter new grade: ")

            student["name"] = new_name
            student["grade"] = new_grade

            print("Record updated.")
            return

    print("Student not found.")

def delete_student():
    student_id = input("Enter ID to delete: ")

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            print("Student deleted.")
            return

    print("Student not found.")

while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")