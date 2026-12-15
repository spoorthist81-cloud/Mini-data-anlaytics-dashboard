"""Chart creation functions for the student dashboard."""

import matplotlib.pyplot as plt


def create_bar_chart(students, marks):
    """Display a bar chart of each student's marks."""
    plt.figure(figsize=(9, 5))
    bars = plt.bar(students, marks)
    plt.title("Student Performance Analysis")
    plt.xlabel("Students")
    plt.ylabel("Marks")
    plt.ylim(0, 100)
    plt.xticks(rotation=25, ha="right")
    plt.grid(axis="y", linestyle="--", alpha=0.35)

    for bar, mark in zip(bars, marks):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 1,
            f"{mark:g}",
            ha="center",
            fontsize=9,
        )

    plt.tight_layout()
    plt.show()


def create_pie_chart(marks, threshold=75):
    """Display the share of students above and at/below a threshold."""
    above = sum(mark > threshold for mark in marks)
    at_or_below = len(marks) - above

    plt.figure(figsize=(6, 6))
    plt.pie(
        [above, at_or_below],
        labels=[f"Above {threshold}", f"{threshold} or Below"],
        autopct="%1.1f%%",
        startangle=90,
    )
    plt.title("Performance Distribution")
    plt.tight_layout()
    plt.show()
