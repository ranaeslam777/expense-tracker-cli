from db import add_expense, get_all, get_db, totals_by_category
from tracker import ExpenseTracker


def test_add_and_get_expenses(tmp_path):
    db_file = tmp_path / "test.db"
    conn = get_db(db_file)
    conn.close()

    add_expense("2025-03-10", "food", "45.5", "Lunch", db_path=db_file)
    rows = get_all(db_file)

    assert len(rows) == 1
    assert rows[0]["category"] == "Food"
    assert rows[0]["amount"] == 45.5


def test_totals_by_category(tmp_path):
    db_file = tmp_path / "test.db"
    add_expense("2025-03-10", "Food", 20.0, "Coffee", db_path=db_file)
    add_expense("2025-03-12", "Food", 30.0, "Dinner", db_path=db_file)
    add_expense("2025-03-15", "Transport", 15.0, "Bus", db_path=db_file)

    totals = totals_by_category(db_path=db_file)
    assert totals["Food"] == 50.0
    assert totals["Transport"] == 15.0


def test_month_filter(tmp_path):
    db_file = tmp_path / "test.db"
    add_expense("2025-03-10", "Food", 25.0, "March", db_path=db_file)
    add_expense("2026-11-05", "Food", 70.0, "Nov", db_path=db_file)

    march_totals = totals_by_category(month="2025-03", db_path=db_file)
    assert march_totals == {"Food": 25.0}


def test_tracker_cleans_bad_whitespace_and_case(tmp_path):
    db_file = tmp_path / "test.db"
    tracker = ExpenseTracker(db_path=db_file)
    tracker.add(" 2025-03-01 ", " study ", "120", " Book ")

    expenses = tracker.get_expenses()
    assert len(expenses) == 1
    assert expenses[0].category == "Study"
    assert expenses[0].amount == 120.0
    assert expenses[0].description == "Book"
