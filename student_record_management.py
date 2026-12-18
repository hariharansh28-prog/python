import csv
from pathlib import Path

FILE_NAME = Path("students.csv")
FIELDS = ["student_id", "name", "course", "marks"]

def load_students():
    """Load student records from the CSV file."""
    if not FILE_NAME.exists():
        return []
    with FILE_NAME.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))

def save_students(students):
    """Save all student records to the CSV file."""
    with FILE_NAME.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)

def add_student():
    students = load_students()
    student_id = input("Enter student ID: ").strip()
    if any(s["student_id"] == student_id for s in students):
        print("A student with this ID already exists.")
        return
    name = input("Enter student name: ").strip()
    course = input("Enter course: ").strip()
    try:
        marks = float(input("Enter marks: "))
        if not 0 <= marks <= 100:
            raise ValueError("Marks must be between 0 and 100.")
    except ValueError as error:
        print("Invalid marks:", error)
        return
    students.append({
        "student_id": student_id,
        "name": name,
        "course": course,
        "marks": str(marks)
    })
    save_students(students)
    print("Student added successfully.")

def view_students():
    students = load_students()
    if not students:
        print("No student records found.")
        return
    print("\\nID | Name | Course | Marks")
    print("-" * 45)
    for s in students:
        print(f'{s["student_id"]} | {s["name"]} | {s["course"]} | {s["marks"]}')

def search_student():
    students = load_students()
    student_id = input("Enter student ID to search: ").strip()
    for student in students:
        if student["student_id"] == student_id:
            print("Record found:", student)
            return
    print("Student not found.")

def update_student():
    students = load_students()
    student_id = input("Enter student ID to update: ").strip()
    for student in students:
        if student["student_id"] == student_id:
            new_name = input(f'New name [{student["name"]}]: ').strip()
            new_course = input(f'New course [{student["course"]}]: ').strip()
            if new_name:
                student["name"] = new_name
            if new_course:
                student["course"] = new_course
            new_marks = input(f'New marks [{student["marks"]}]: ').strip()
            if new_marks:
                try:
                    value = float(new_marks)
                    if not 0 <= value <= 100:
                        raise ValueError("Marks must be between 0 and 100.")
                    student["marks"] = str(value)
                except ValueError as error:
                    print("Invalid marks:", error)
                    return
            save_students(students)
            print("Student updated successfully.")
            return
    print("Student not found.")

def delete_student():
    students = load_students()
    student_id = input("Enter student ID to delete: ").strip()
    updated = [s for s in students if s["student_id"] != student_id]
    if len(updated) == len(students):
        print("Student not found.")
        return
    save_students(updated)
    print("Student deleted successfully.")

def main():
    while True:
        print("\\nSTUDENT RECORD MANAGEMENT SYSTEM")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student")
        print("4. Update student")
        print("5. Delete student")
        print("6. Exit")
        choice = input("Choose an option (1-6): ").strip()
        try:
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
                print("Thank you!")
                break
            else:
                print("Please choose a number from 1 to 6.")
        except (OSError, csv.Error) as error:
            print("File operation failed:", error)

if __name__ == "__main__":
    main()
