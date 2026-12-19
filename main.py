import argparse
from db import DB_PATH, import_csv
from tracker import ExpenseTracker


def cmd_import(args, tracker):
    added, skipped = import_csv(args.csv_path, tracker.db_path)
    print(f"Imported {added} expenses ({skipped} skipped).")


def cmd_summary(args, tracker):
    totals = tracker.totals(month=args.month)
    total_spent = sum(totals.values())

    if args.month:
        print(f"Summary for {args.month}:")
    else:
        print("Summary (all time):")

    if not totals:
        print("No expenses found.")
        return

    for category, amount in totals.items():
        print(f"  {category:<12} {amount:>8.2f}")
    print(f"Total: {total_spent:.2f}")


def cmd_add(args, tracker):
    tracker.add(args.date, args.category, args.amount, args.description)
    print("Expense added.")


def build_parser():
    parser = argparse.ArgumentParser(
        description="Expense Tracker CLI (SQLite)")
    parser.add_argument(
        "--db",
        default=str(DB_PATH),
        help="Path to SQLite database file (default: expenses.db)",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    import_parser = subparsers.add_parser(
        "import", help="Import expenses from CSV")
    import_parser.add_argument("csv_path", help="Path to CSV file")

    summary_parser = subparsers.add_parser(
        "summary", help="Show totals by category")
    summary_parser.add_argument(
        "--month", help="Filter by YYYY-MM, e.g. 2025-03")

    add_parser = subparsers.add_parser("add", help="Add a single expense")
    add_parser.add_argument("date", help="Date (YYYY-MM-DD)")
    add_parser.add_argument("category", help="Category name")
    add_parser.add_argument("amount", type=float, help="Amount")
    add_parser.add_argument("description", help="Short description")

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    tracker = ExpenseTracker(db_path=args.db)

    try:
        if args.command == "import":
            cmd_import(args, tracker)
        elif args.command == "summary":
            cmd_summary(args, tracker)
        elif args.command == "add":
            cmd_add(args, tracker)
    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
