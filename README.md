# Expense Tracker CLI (Week 2)

A command-line expense tracker in Python using object-oriented classes (`Expense` and `ExpenseTracker`) and file storage functions (`storage.py`).

## Features
- Load expenses from `data/expenses.csv`, skip invalid rows, and count skipped entries
- Normalize category names
- View all expenses, total spent, totals by category, and biggest expense
- Add a new expense and append it to the CSV file
- Search expenses by description (case-insensitive)
- Export category totals to `report.json`

## Project Structure
- `main.py` — CLI menu and user input
- `tracker.py` — `Expense` and `ExpenseTracker` classes
- `storage.py` — CSV read/append and JSON report export
- `data/expenses.csv` — Expense records
- `report.json` — Exported category totals

## How to Run
```bash
py main.py
``` 