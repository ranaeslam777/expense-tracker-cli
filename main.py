import csv


def load_expenses(path: str) -> list[dict]:
    expenses: list[dict] = []
    with open(path, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)
    return expenses


def total_spent(expenses: list[dict]) -> float:
    total = 0.0
    for row in expenses:
        total += row["amount"]
    return total


def totals_by_category(expenses: list[dict]) -> dict[str, float]:
    totals: dict[str, float] = {}
    for row in expenses:
        category = row["category"]
        totals[category] = totals.get(category, 0.0) + row["amount"]
    return totals


def biggest_expense(expenses: list[dict]) -> dict | None:
    if not expenses:
        return None
    return max(expenses, key=lambda row: row["amount"])


def main() -> None:
    expenses = load_expenses("data/expenses.csv")

    while True:
        print("\n=== Expense Summary Menu ===")
        print("1) Show all")
        print("2) Totals by category")
        print("3) Biggest expense")
        print("4) Quit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            if not expenses:
                print("No expenses found.")
                continue
            print(
                f"\n{'Date':<12} {'Category':<12} {'Amount':>10}  {'Description'}")
            print("-" * 60)
            for row in expenses:
                print(
                    f"{row['date']:<12} "
                    f"{row['category']:<12} "
                    f"{row['amount']:>10.2f}  "
                    f"{row['description']}"
                )
            print("-" * 60)
            print(f"{'Total spent:':<25} {total_spent(expenses):>10.2f}")

        elif choice == "2":
            category_totals = totals_by_category(expenses)
            print(f"\n{'Category':<14} {'Total':>10}")
            print("-" * 26)
            for category, amount in category_totals.items():
                print(f"{category:<14} {amount:>10.2f}")

        elif choice == "3":
            top_expense = biggest_expense(expenses)
            if top_expense is None:
                print("\nNo expenses found.")
            else:
                print("\nBiggest expense:")
                print(
                    f"  Date:        {top_expense['date']}\n"
                    f"  Category:    {top_expense['category']}\n"
                    f"  Description: {top_expense['description']}\n"
                    f"  Amount:      {top_expense['amount']:.2f}"
                )

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
