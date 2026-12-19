# Expense Tracker CLI (Week 3)

A command-line expense tracker in Python using SQLite (`sqlite3`) for storage and `argparse` for subcommands.

## Features
- Store expenses in a local SQLite database (`expenses.db`)
- Import data from CSV while skipping invalid rows and duplicates
- View totals by category (`GROUP BY category`) and filter by month (`--month YYYY-MM`)
- Add a new expense directly from the command line
- Parameterized SQL queries (`?` placeholders) and clear one-line error messages

## Project Structure
- `main.py` – CLI interface and subcommands (`import`, `summary`, `add`)
- `tracker.py` – `Expense` and `ExpenseTracker` classes
- `db.py` – SQLite connection, table creation, queries, and CSV import
- `expenses.db` – SQLite database file

## How to Run
```bash
py main.py --help
py main.py import data/expenses.csv
py main.py summary
py main.py summary --month 2026-11
py main.py add 2025-03-10 Food 45.5 "Lunch"
```