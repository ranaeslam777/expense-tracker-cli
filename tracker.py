class Expense:
    def __init__(self, date, category, description, amount):
        self.date = date.strip()
        self.category = category.strip().title()
        self.description = description.strip()
        self.amount = float(amount)

    def __str__(self):
        return (
            f"{self.date:<12} | {self.category:<12} | "
            f"{self.amount:>8.2f} | {self.description}"
        )


class ExpenseTracker:
    def __init__(self, expenses=None):
        self.expenses = list(expenses) if expenses is not None else []

    def add_expense(self, expense):
        self.expenses.append(expense)

    def total_spent(self):
        return sum(item.amount for item in self.expenses)

    def totals_by_category(self):
        totals = {}
        for item in self.expenses:
            category = item.category.strip().title()
            totals[category] = totals.get(category, 0.0) + item.amount
        return totals

    def biggest_expense(self):
        if not self.expenses:
            return None
        return max(self.expenses, key=lambda item: item.amount)

    def search_by_description(self, keyword):
        query = keyword.strip().lower()
        return [item for item in self.expenses if query in item.description.lower()]
