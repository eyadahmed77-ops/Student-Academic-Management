# Student Academic Management System

SUBJECTS = ("Math", "English", "Python")

students = []
student_ids = set()


# 1. Get Non Empty Text
def get_non_empty_text(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Input cannot be empty!")


# 2. Get Integer
def get_integer(prompt, minimum=None, maximum=None):
    while True:
        try:
            value = int(input(prompt))

            if minimum is not None and value < minimum:
                print("Value is too small!")

            elif maximum is not None and value > maximum:
                print("Value is too large!")

            else:
                return value

        except ValueError:
            print("Please enter a valid number!")


# 3. Get Grade
def get_grade(prompt):
    while True:
        try:
            grade = float(input(prompt))

            if 0 <= grade <= 100:
                return grade

            print("Grade must be between 0 and 100!")

        except ValueError:
            print("Please enter a valid grade!")


# 4. Find Student
def find_student(student_id):
    for student in students:

        if student["id"] == student_id:
            return student

    return None


# 5. Add Student
def add_student():

    print("\n--- Add Student ---")

    student_id = get_non_empty_text("Enter Student ID: ")

    if student_id in student_ids:
        print("Student ID already exists!")
        return False

    name = get_non_empty_text("Enter Student Name: ")

    age = get_integer(
        "Enter Student Age: ", 1, 120
    )

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "grades": {}
    }

    students.append(student)
    student_ids.add(student_id)

    print("Student Added Successfully!")

    return True


# 6. Display Student
def display_student(student):

    print("\nStudent ID:", student["id"])
    print("Name:", student["name"])
    print("Age:", student["age"])

    if student["grades"]:

        print("Grades:")

        for subject, grade in student["grades"].items():
            print(subject, ":", grade)

    else:
        print("No Grades Available!")


# 7. View Students
def view_students():

    print("\n--- All Students ---")

    if not students:
        print("No Students Found!")
        return

    for student in students:
        display_student(student)


# 8. Search Student
def search_student():

    student_id = get_non_empty_text(
        "Enter Student ID: "
    )

    student = find_student(student_id)

    if student is None:
        print("Student Not Found!")
        return None

    display_student(student)

    return student


# 9. Add Grades
def add_or_update_grades():

    student_id = get_non_empty_text(
        "Enter Student ID: "
    )

    student = find_student(student_id)

    if student is None:
        print("Student Not Found!")
        return False

    for subject in SUBJECTS:

        grade = get_grade(
            "Enter " + subject + " Grade: "
        )

        student["grades"][subject] = grade

    print("Grades Saved Successfully!")

    return True


# 10. Calculate Average
def calculate_average(student):

    grades = student["grades"]

    if not grades:
        return None, None

    total = sum(grades.values())

    average = total / len(grades)

    return total, average


# 11. Student Report
def show_student_report():

    student_id = get_non_empty_text(
        "Enter Student ID: "
    )

    student = find_student(student_id)

    if student is None:
        print("Student Not Found!")
        return None

    total, average = calculate_average(student)

    if average is None:
        print("No Grades Available!")
        return None

    if average >= 50:
        status = "Pass"

    else:
        status = "Needs Improvement"

    print("\n--- Student Report ---")

    print("Name:", student["name"])
    print("Total:", total)
    print("Average:", round(average, 2))
    print("Result:", status)

    return average


# 12. Delete Student
def delete_student():

    student_id = get_non_empty_text(
        "Enter Student ID: "
    )

    student = find_student(student_id)

    if student is None:
        print("Student Not Found!")
        return False

    students.remove(student)

    student_ids.remove(student_id)

    print("Student Deleted Successfully!")

    return True


# 13. Class Summary
def show_class_summary():

    if not students:
        print("No Students Found!")
        return None

    averages = []

    for student in students:

        total, average = calculate_average(student)

        if average is not None:
            averages.append(average)

    print("\n--- Class Summary ---")

    print("Number of Students:", len(students))

    print("Students With Grades:", len(averages))

    if not averages:
        print("No Grades Available!")
        return None

    class_average = sum(averages) / len(averages)

    print("Class Average:", round(class_average, 2))

    return class_average


# 14. Main Program
def main():

    while True:

        print("\n================================")
        print(" STUDENT ACADEMIC MANAGEMENT")
        print("================================")

        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Add / Update Grades")
        print("5. Calculate Student Report")
        print("6. Delete Student")
        print("7. Class Summary")
        print("8. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            add_or_update_grades()

        elif choice == "5":
            show_student_report()

        elif choice == "6":
            delete_student()

        elif choice == "7":
            show_class_summary()

        elif choice == "8":
            print("Thank You!")
            break

        else:
            print("Invalid Choice! Try Again.")


# Start Program
if __name__ == "__main__":
    main()