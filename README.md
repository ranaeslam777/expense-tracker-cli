# Expense Tracker (CLI + Flask Dashboard)

A Python expense tracker built across Weeks 3–4 of the AI Engineer Internship, combining a SQLite database (`sqlite3`), a CLI tool, a Flask web dashboard, and automated `pytest` unit tests.

## Features
- Store expenses in a local SQLite database (`expenses.db`)
- Import data from CSV while skipping invalid rows and duplicates
- View total spending and category totals on a Flask dashboard (`/`)
- Browse, filter by month (`?month=YYYY-MM`), and add expenses via a web form (`/expenses`) with validation
- Parameterized SQL queries (`?` placeholders) and automated unit tests using `pytest` and `tmp_path`

## Project Structure
- `app.py` – Flask web application and routes (`/`, `/expenses`)
- `templates/` – Jinja2 HTML templates (`index.html`, `expenses.html`)
- `tests/` – Automated test suite (`test_tracker.py`)
- `main.py` – CLI interface and subcommands (`import`, `summary`, `add`)
- `tracker.py` – `Expense` and `ExpenseTracker` classes
- `db.py` – SQLite connection, table creation, queries, and CSV import
- `storage.py` – Storage helpers
- `data/expenses.csv` – Sample CSV input file
- `expenses.db` – SQLite database file
- `requirements.txt` – Python dependencies (`flask`, `pytest`)

## Setup & Installation
```bash
python -m pip install -r requirements.txt
```