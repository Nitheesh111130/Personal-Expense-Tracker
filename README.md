# Personal Expense Tracker with CSV

A simple Python program to record and check daily personal expenses. All expenses are saved in a CSV file so they stay stored even after closing the program.

## Features

- Add a new expense with date, category, description, and amount
- View all saved expenses in a table
- Filter expenses by category or by month
- See total spending per category, the grand total, and the biggest single expense
- Automatically creates `expenses.csv` with headers if it is missing

## How to Run

Make sure Python 3 is installed, then open a terminal in this folder and run:

```bash
python expense_tracker.py
```

## CSV File Format

Expenses are stored in `expenses.csv` with the following columns:

```csv
date,category,description,amount
2026-11-02,Food,Grocery shopping,54.80
```

- `date`: Expense date in `YYYY-MM-DD` format
- `category`: Type of expense (for example, `Food`, `Transport`, `Bills`)
- `description`: Short note about the expense
- `amount`: Expense amount as a non-negative number
