"""Functions for loading and analysing student marks."""

import csv
from pathlib import Path

DATA_FILE = Path(__file__).with_name("data.csv")


def load_student_data(file_path=DATA_FILE):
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
