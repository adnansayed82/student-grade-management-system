import json
from pathlib import Path

DATA_FILE = Path("students.json")

def load_students():
    if DATA_FILE.exists():
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return {}

def save_students(students):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=2)

def calculate_grade(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"

def add_student(students):
    student_id = input("Student ID: ").strip()
    name = input("Student Name: ").strip()
    department = input("Department: ").strip()

    students[student_id] = {
        "name": name,
        "department": department,
        "courses": []
    }
    save_students(students)
    print("Student added successfully.")

def add_course_mark(students):
    student_id = input("Student ID: ").strip()
    if student_id not in students:
        print("Student not found.")
        return

    course = input("Course name: ").strip()
    score = float(input("Score: "))

    students[student_id]["courses"].append({
        "course": course,
        "score": score,
        "grade": calculate_grade(score)
    })

    save_students(students)
    print("Course mark added.")

def show_report(students):
    student_id = input("Student ID: ").strip()
    student = students.get(student_id)

    if not student:
        print("Student not found.")
        return

    print("\n--- Academic Report ---")
    print(f"ID: {student_id}")
    print(f"Name: {student['name']}")
    print(f"Department: {student['department']}")

    courses = student["courses"]
    if not courses:
        print("No course marks added.")
        return

    total = 0
    for item in courses:
        total += item["score"]
        print(f"{item['course']}: {item['score']} ({item['grade']})")

    average = total / len(courses)
    print(f"Average Score: {average:.2f}")
    print(f"Final Grade: {calculate_grade(average)}")

def list_students(students):
    print("\n--- Student List ---")
    if not students:
        print("No students found.")
        return

    for student_id, student in students.items():
        print(f"{student_id} - {student['name']} - {student['department']}")

def main():
    students = load_students()

    while True:
        print("\nStudent Grade Management System")
        print("1. Add Student")
        print("2. Add Course Mark")
        print("3. Show Report")
        print("4. List Students")
        print("5. Exit")

        choice = input("Choose option: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            add_course_mark(students)
        elif choice == "3":
            show_report(students)
        elif choice == "4":
            list_students(students)
        elif choice == "5":
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
