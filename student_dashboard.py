"""
Mini Data Analytics Dashboard
Project by Spoorthi S Togunasi

Run:
    python student_dashboard.py
"""

from analysis import load_student_data, calculate_statistics, students_above_average
from visualization import create_bar_chart, create_pie_chart


def display_dashboard(students, marks, stats, above_average):
    print("=" * 42)
    print("       STUDENT ANALYTICS DASHBOARD")
    print("=" * 42)
    print(f"Total Students : {stats['total_students']}")
    print(f"Average Marks  : {stats['average_marks']:.2f}")
    print(f"Highest Marks  : {stats['highest_marks']}")
    print(f"Lowest Marks   : {stats['lowest_marks']}")
    print(f"Pass Percentage: {stats['pass_percentage']:.1f}%")
    print("\nStudents scoring above average:")

    if above_average:
        for student, mark in above_average:
            print(f"  {student} - {mark}")
    else:
        print("  No students scored above average.")

    print("\nGenerating charts...")


def main():
    try:
        students, marks = load_student_data()
        stats = calculate_statistics(marks)
        above_average = students_above_average(students, marks, stats["average_marks"])

        display_dashboard(students, marks, stats, above_average)
        create_bar_chart(students, marks)
        create_pie_chart(marks)
        print("Dashboard completed successfully.")

    except (FileNotFoundError, ValueError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
