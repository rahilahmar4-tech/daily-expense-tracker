# Daily Expense Tracker

A simple Python-based terminal application that helps users record daily expenses and view monthly spending summaries.

## Features

- Add expenses with date, category, amount, and note.
- Validate dates and expense amounts.
- Reject empty, invalid, and negative amounts.
- Save expense records in a CSV file.
- Calculate total monthly spending.
- Display category-wise spending.
- Identify the largest expense.

## Technologies Used

- Python 3
- CSV
- datetime
- decimal
- pathlib

## Project Structure

```text
daily-expense-tracker/
│
├── expense_tracker.py
├── expenses.csv
└── README.md
```

## How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in VS Code or a terminal.
4. Run:

```bash
python expense_tracker.py
```

## How to Use

1. Select option 1 to add an expense.
2. Enter the date, category, amount, and note.
3. Select option 2 to view the monthly summary.
4. Enter the month in YYYY-MM format.
5. Select option 3 to exit.

## Learning Outcomes

This project demonstrates Python functions, loops, conditional statements, exception handling, file handling, CSV operations, and basic data processing.

## Author

Created as a beginner Python programming project.
