"""
Student Grade Analyzer
A beginner-friendly command-line application for analyzing student marks.
"""

PASS_MARK = 40
MAX_MARK = 100


def get_non_empty_text(prompt):
    """Ask until the user enters a non-empty value."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def get_positive_integer(prompt, minimum=1, maximum=100):
    """Read and validate an integer within the given range."""
    while True:
        raw_value = input(prompt).strip()
        try:
            value = int(raw_value)
            if minimum <= value <= maximum:
                return value
            print(f"Enter a number between {minimum} and {maximum}.")
        except ValueError:
            print("Please enter a valid whole number.")


def collect_student():
    """Collect one student's name, roll number, and subject marks."""
    name = get_non_empty_text("\nStudent name: ")
    roll_number = get_non_empty_text("Roll number: ")
    subject_count = get_positive_integer("Number of subjects: ", 1, 15)

    marks = {}
    for index in range(subject_count):
        subject = get_non_empty_text(f"Subject {index + 1} name: ")
        while subject in marks:
            print("That subject is already entered. Use a different name.")
            subject = get_non_empty_text(f"Subject {index + 1} name: ")
        marks[subject] = get_positive_integer(
            f"Marks in {subject} (0-{MAX_MARK}): ", 0, MAX_MARK
        )

    return {
        "name": name,
        "roll_number": roll_number,
        "marks": marks,
    }


def calculate_total(marks):
    """Return the sum of all subject marks."""
    return sum(marks.values())


def calculate_average(marks):
    """Return the average mark, or zero if no marks are present."""
    if not marks:
        return 0
    return calculate_total(marks) / len(marks)


def determine_grade(average):
    """Convert an average mark into a letter grade."""
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    elif average >= PASS_MARK:
        return "E"
    return "F"


def determine_status(marks):
    """A student passes only when every subject meets the pass mark."""
    if marks and all(mark >= PASS_MARK for mark in marks.values()):
        return "PASS"
    return "FAIL"


def display_student_report(student):
    """Print a formatted academic report for one student."""
    marks = student["marks"]
    total = calculate_total(marks)
    average = calculate_average(marks)
    grade = determine_grade(average)
    status = determine_status(marks)

    print("\n" + "=" * 42)
    print("           STUDENT GRADE REPORT")
    print("=" * 42)
    print(f"Name       : {student['name']}")
    print(f"Roll number: {student['roll_number']}")
    print("-" * 42)
    print(f"{'Subject':<25}{'Marks':>10}")
    print("-" * 42)

    for subject, mark in marks.items():
        print(f"{subject:<25}{mark:>10}")

    print("-" * 42)
    print(f"Total      : {total}/{len(marks) * MAX_MARK}")
    print(f"Average    : {average:.2f}%")
    print(f"Grade      : {grade}")
    print(f"Result     : {status}")
    print("=" * 42)


def display_class_summary(students):
    """Show a short summary for all students entered in this session."""
    if not students:
        print("\nNo student records are available.")
        return

    print("\n" + "=" * 55)
    print("                  CLASS SUMMARY")
    print("=" * 55)
    print(f"{'Name':<20}{'Roll No.':<12}{'Average':>10}{'Grade':>7}{'Status':>9}")
    print("-" * 55)

    for student in students:
        average = calculate_average(student["marks"])
        grade = determine_grade(average)
        status = determine_status(student["marks"])
        print(
            f"{student['name'][:19]:<20}"
            f"{student['roll_number'][:11]:<12}"
            f"{average:>9.2f}%{grade:>7}{status:>9}"
        )

    class_averages = [calculate_average(s["marks"]) for s in students]
    print("-" * 55)
    print(f"Students recorded : {len(students)}")
    print(f"Class average     : {sum(class_averages) / len(class_averages):.2f}%")
    print("=" * 55)


def main():
    """Run the application menu."""
    students = []

    print("Welcome to the Student Grade Analyzer!")

    while True:
        print("\nMENU")
        print("1. Add student and calculate performance")
        print("2. View class summary")
        print("3. Exit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            student = collect_student()
            students.append(student)
            display_student_report(student)
        elif choice == "2":
            display_class_summary(students)
        elif choice == "3":
            print("Thank you for using Student Grade Analyzer. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
