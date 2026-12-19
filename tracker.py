from db import DB_PATH, add_expense, get_all, get_db, totals_by_category


class Expense:
    def __init__(self, date, category, amount, description, expense_id=None):
        self.id = expense_id
        self.date = date.strip()
        self.category = category.strip().title()
        self.amount = float(amount)
        self.description = description.strip()

    def __str__(self):
        return (
            f"{self.date:<12} | {self.category:<12} | "
            f"{self.amount:>8.2f} | {self.description}"
        )


class ExpenseTracker:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path
        conn = get_db(self.db_path)
        conn.close()

    def get_expenses(self):
        rows = get_all(self.db_path)
        return [
            Expense(
                date=r["date"],
                category=r["category"],
                amount=r["amount"],
                description=r["description"],
                expense_id=r["id"],
            )
            for r in rows
        ]

    def add(self, date, category, amount, description):
        add_expense(date, category, amount, description, self.db_path)

    def totals(self, month=None):
        return totals_by_category(month=month, db_path=self.db_path)

    def total_spent(self, month=None):
        return sum(self.totals(month=month).values())
