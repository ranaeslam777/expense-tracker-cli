import csv
import sqlite3
from pathlib import Path

DB_PATH = Path("expenses.db")


def get_db(db_path=DB_PATH):
    conn = sqlite3.connect(db_path)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT NOT NULL
        )
        """
    )
    conn.commit()
    return conn


def add_expense(date, category, amount, description, db_path=DB_PATH):
    conn = get_db(db_path)
    conn.execute(
        "INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)",
        (date.strip(), category.strip().title(),
         float(amount), description.strip()),
    )
    conn.commit()
    conn.close()


def get_all(db_path=DB_PATH):
    conn = get_db(db_path)
    rows = conn.execute(
        "SELECT id, date, category, amount, description FROM expenses ORDER BY date, id"
    ).fetchall()
    conn.close()
    return [
        {
            "id": r[0],
            "date": r[1],
            "category": r[2],
            "amount": r[3],
            "description": r[4],
        }
        for r in rows
    ]


def totals_by_category(month=None, db_path=DB_PATH):
    conn = get_db(db_path)
    if month:
        rows = conn.execute(
            "SELECT category, SUM(amount) FROM expenses WHERE date LIKE ? GROUP BY category",
            (f"{month.strip()}%",),
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT category, SUM(amount) FROM expenses GROUP BY category"
        ).fetchall()
    conn.close()
    return {category: float(total) for category, total in rows}


def import_csv(csv_path, db_path=DB_PATH):
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {csv_path}")

    existing = {(r["date"], r["category"], r["amount"], r["description"])
                for r in get_all(db_path)}
    added = 0
    skipped = 0

    with open(path, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        required = {"date", "category", "amount", "description"}
        if not reader.fieldnames or not required.issubset({c.strip().lower() for c in reader.fieldnames}):
            raise ValueError("CSV file is missing required columns.")

        for row in reader:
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

            key = (date, category, amount, description)
            if key in existing:
                continue

            add_expense(date, category, amount, description, db_path)
            existing.add(key)
            added += 1

    return added, skipped
