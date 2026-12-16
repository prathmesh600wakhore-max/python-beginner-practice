
import csv

SUBJECTS = ["Python", "Mathematics", "Physics"]
PASS_MARKS = 35


def get_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter {subject} marks (0-100): "))
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    elif percentage >= 35:
        return "E"
    else:
        return "F"


def add_student():
    name = input("\nEnter student name: ").strip()

    while not name:
        print("Name cannot be empty.")
        name = input("Enter student name: ").strip()

    marks = {}

    for subject in SUBJECTS:
        marks[subject] = get_marks(subject)

    total = sum(marks.values())
    percentage = total / len(SUBJECTS)
    grade = calculate_grade(percentage)

    passed = all(mark >= PASS_MARKS for mark in marks.values())

    return {
        "name": name,
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade,
        "result": "PASS" if passed else "FAIL"
    }


def display_report(students):
    print("\n========== STUDENT REPORT ==========")

    for student in students:
        print("\nName:", student["name"])

        for subject, marks in student["marks"].items():
            print(subject + ":", marks)

        print("Total:", student["total"])
        print("Percentage:", round(student["percentage"], 2), "%")
        print("Grade:", student["grade"])
        print("Result:", student["result"])

    print("\n========== CLASS SUMMARY ==========")

    average = sum(s["percentage"] for s in students) / len(students)
    topper = max(students, key=lambda s: s["percentage"])
    passed = sum(1 for s in students if s["result"] == "PASS")

    print("Class Average:", round(average, 2), "%")
    print("Topper:", topper["name"])
    print("Topper Percentage:", round(topper["percentage"], 2), "%")
    print("Students Passed:", passed)
    print("Students Failed:", len(students) - passed)


def export_csv(students):
    with open("student_results.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Name", *SUBJECTS,
            "Total", "Percentage", "Grade", "Result"
        ])

        for student in students:
            writer.writerow([
                student["name"],
                *student["marks"].values(),
                student["total"],
                round(student["percentage"], 2),
                student["grade"],
                student["result"]
            ])

    print("\nResults exported to student_results.csv")


def main():
    students = []

    print("===================================")
    print("   STUDENT PERFORMANCE ANALYZER")
    print("===================================")

    try:
        count = int(input("How many students? "))

        if count <= 0:
            print("Enter at least one student.")
            return

    except ValueError:
        print("Please enter a valid whole number.")
        return

    for i in range(count):
        print(f"\nStudent {i + 1}")
        students.append(add_student())

    display_report(students)
    export_csv(students)

    print("\nThank you for using the analyzer!")


if __name__ == "__main__":
    main()
