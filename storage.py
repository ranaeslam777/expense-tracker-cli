import csv
import json
from tracker import Expense


def load_expenses(filepath):
    expenses = []
    skipped = 0

    with open(filepath, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if not row:
                skipped += 1
                continue

            date = (row.get("date") or "").strip()
            category = (row.get("category") or "").strip().title()
            description = (row.get("description") or "").strip()
            raw_amount = (row.get("amount") or "").strip()

            if not date or not category or not description or not raw_amount:
                skipped += 1
                continue

            try:
                amount = float(raw_amount)
            except ValueError:
                skipped += 1
                continue

            expenses.append(Expense(date, category, description, amount))

    return expenses, skipped


def append_expense(filepath, expense):
    with open(filepath, mode="a", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([expense.date, expense.category,
                        expense.amount, expense.description])


def export_report_json(totals_by_category, filepath="report.json"):
    with open(filepath, mode="w", encoding="utf-8") as file:
        json.dump(totals_by_category, file, indent=2)
