# Expense Tracker

A small terminal-based Python tool for reading expense records from a CSV file and checking quick spending summaries. I built this as my Week 1 project during the SkillMe Python Engineering internship to practice file handling, dictionaries, and clean function design without external libraries.

## What it does

- Reads expense entries from `data/expenses.csv` using `csv.DictReader` and converts amounts to `float` so calculations stay accurate.
- Lets you view all recorded expenses in an aligned terminal table along with the overall total.
- Groups expenses by category (`Food`, `Transport`, `Study`, etc.) to show where money goes.
- Finds the single highest expense in the dataset.

## Files

- `main.py` — contains the data loader, summary functions, and the CLI menu loop.
- `data/expenses.csv` — sample dataset with `date,category,description,amount` columns.

## How to run

Make sure you have Python 3 installed, then run from inside the project folder:

```bash
python main.py
```

(On Windows, `py main.py` also works.)

Once started, pick a number from `1` to `4` in the menu to inspect the data or exit. 