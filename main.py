from pathlib import Path
from storage import append_expense, export_report_json, load_expenses
from tracker import Expense, ExpenseTracker

CSV_PATH = Path("data") / "expenses.csv"
REPORT_PATH = Path("report.json")


def print_menu():
    print("\n--- Expense Tracker ---")
    print("1. View all expenses")
    print("2. View total spent")
    print("3. View totals by category")
    print("4. View biggest expense")
    print("5. Add expense")
    print("6. Search by description")
    print("7. Export report to JSON")
    print("0. Exit")


def ask_amount():
    while True:
        text = input("Amount: ").strip()
        try:
            amount = float(text)
            if amount < 0:
                print("Amount cannot be negative.")
                continue
            return amount
        except ValueError:
            print("Please enter a valid number.")


def main():
    expenses, skipped = load_expenses(CSV_PATH)
    tracker = ExpenseTracker(expenses)

    if skipped > 0:
        print(
            f"Loaded {len(tracker.expenses)} valid expenses (skipped {skipped} invalid rows)."
        )

    while True:
        print_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            if not tracker.expenses:
                print("No expenses found.")
            else:
                print(
                    f"\n{'Date':<12} | {'Category':<12} | {'Amount':>8} | Description"
                )
                print("-" * 55)
                for expense in tracker.expenses:
                    print(expense)

        elif choice == "2":
            print(f"\nTotal spent: {tracker.total_spent():.2f}")

        elif choice == "3":
            totals = tracker.totals_by_category()
            if not totals:
                print("No expenses found.")
            else:
                print(f"\n{'Category':<15} | {'Total':>10}")
                print("-" * 28)
                for category, total in totals.items():
                    print(f"{category:<15} | {total:>10.2f}")

        elif choice == "4":
            biggest = tracker.biggest_expense()
            if biggest is None:
                print("No expenses found.")
            else:
                print("\nBiggest expense:")
                print(biggest)

        elif choice == "5":
            date = input("Date (YYYY-MM-DD): ").strip()
            category = input("Category: ").strip()
            description = input("Description: ").strip()

            if not date or not category or not description:
                print("Date, category, and description are required.")
                continue

            amount = ask_amount()
            expense = Expense(date, category, description, amount)
            tracker.add_expense(expense)
            append_expense(CSV_PATH, expense)
            print("Expense added and saved.")

        elif choice == "6":
            keyword = input("Search keyword: ").strip()
            matches = tracker.search_by_description(keyword)
            if not matches:
                print("No matching expenses found.")
            else:
                print(f"\nMatches ({len(matches)}):")
                for expense in matches:
                    print(expense)

        elif choice == "7":
            totals = tracker.totals_by_category()
            export_report_json(totals, REPORT_PATH)
            print(f"Saved report to {REPORT_PATH}.")

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Pick a number from 0 to 7.")


if __name__ == "__main__":
    main()
