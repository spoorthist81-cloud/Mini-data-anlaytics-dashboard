# Mini Data Analytics Dashboard

**Project by Spoorthi S Togunasi**

A beginner-friendly Python project that analyses student marks from a CSV dataset and presents the results using Matplotlib charts.

## Features

- Reads student names and marks from `data.csv`.
- Calculates the number of students, average, highest and lowest marks.
- Calculates pass percentage using 35 as the pass mark.
- Lists students scoring above the class average.
- Generates a bar chart of individual student marks.
- Generates a pie chart showing the distribution above and at/below 75.

## Project Structure

```text
Mini-Data-Analytics-Dashboard/
├── student_dashboard.py
├── analysis.py
├── visualization.py
├── data.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## Requirements

- Python 3.8 or later
- Matplotlib

## Installation

Clone or download this repository, open a terminal in the project folder, and install the dependency:

```bash
pip install -r requirements.txt
```

## Run the Dashboard

```bash
python student_dashboard.py
```

The summary statistics appear in the terminal. Two charts open: a student-wise bar chart and a performance-distribution pie chart.

## Customise the Dataset

Edit `data.csv` and add records using the same column format:

```csv
student,marks
Aarav,85
Riya,92
```

Marks must be between 0 and 100.

## Technologies Used

- Python
- CSV module
- Matplotlib

## Learning Outcomes

This project demonstrates basic data handling, statistical calculations, modular Python programming, and data visualisation.
