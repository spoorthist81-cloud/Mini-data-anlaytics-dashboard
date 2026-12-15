"""Functions for entering, loading, and analysing student marks."""

import csv
from pathlib import Path

DATA_FILE = Path(__file__).with_name("data.csv")


def enter_student_data():
    """Ask the user to enter student names and marks."""
    students = []
    marks = []

    print("\nENTER STUDENT MARKS")
    print("-" * 30)

    while True:
        try:
            total = int(input("How many students' marks do you want to enter? "))
            if total > 0:
                break
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Please enter a valid whole number.")

    for number in range(1, total + 1):
        print(f"\nStudent {number}")

        while True:
            name = input("Enter student name: ").strip()
            if name:
                break
            print("Name cannot be empty. Please try again.")

        while True:
            try:
                mark = float(input(f"Enter marks for {name} (0-100): "))
                if 0 <= mark <= 100:
                    break
                print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter marks as a number.")

        students.append(name)
        marks.append(mark)

    return students, marks


def load_student_data(file_path=DATA_FILE):
    """Let the user enter marks or load the existing CSV dataset."""
    print("\nChoose how you want to provide student marks:")
    print("1. Enter student names and marks")
    print("2. Use the existing data.csv file")

    while True:
        choice = input("Enter your choice (1 or 2): ").strip()

        if choice == "1":
            return enter_student_data()
        elif choice == "2":
            return read_student_data(file_path)
        else:
            print("Invalid choice. Please enter 1 or 2.")


def read_student_data(file_path):
    """Read student names and marks from a CSV file."""
    students = []
    marks = []

    with open(file_path, mode="r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)

        if not reader.fieldnames or not {"student", "marks"}.issubset(reader.fieldnames):
            raise ValueError("CSV must contain 'student' and 'marks' columns.")

        for row in reader:
            name = row["student"].strip()
            try:
                mark = float(row["marks"])
            except (TypeError, ValueError):
                raise ValueError(f"Invalid mark for student: {name or 'Unknown'}")

            if not name:
                raise ValueError("Student names cannot be empty.")
            if not 0 <= mark <= 100:
                raise ValueError(f"Marks for {name} must be between 0 and 100.")

            students.append(name)
            marks.append(mark)

    if not marks:
        raise ValueError("The dataset contains no student records.")

    return students, marks


def calculate_statistics(marks, pass_mark=35):
    """Return useful summary statistics for a list of marks."""
    if not marks:
        raise ValueError("Cannot analyse an empty marks list.")

    total = len(marks)
    passed = sum(mark >= pass_mark for mark in marks)

    return {
        "total_students": total,
        "average_marks": sum(marks) / total,
        "highest_marks": max(marks),
        "lowest_marks": min(marks),
        "pass_percentage": (passed / total) * 100,
    }


def students_above_average(students, marks, average):
    """Return (name, mark) pairs for students above the average."""
    return [
        (student, mark)
        for student, mark in zip(students, marks)
        if mark > average
    ]
