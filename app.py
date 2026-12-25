from flask import Flask, redirect, render_template, request, url_for

from db import DB_PATH, add_expense, get_all, get_db, totals_by_category

app = Flask(__name__)


def ensure_db(db_path=DB_PATH):
    conn = get_db(db_path)
    conn.close()


@app.route("/")
def index():
    ensure_db()
    totals = totals_by_category()
    total_spent = sum(totals.values())
    return render_template("index.html", totals=totals, total_spent=total_spent)


@app.route("/expenses", methods=["GET", "POST"])
def expenses():
    ensure_db()
    error = None

    if request.method == "POST":
        date = request.form.get("date", "").strip()
        category = request.form.get("category", "").strip()
        amount_raw = request.form.get("amount", "").strip()
        description = request.form.get("description", "").strip()

        try:
            amount = float(amount_raw)
            if amount <= 0:
                raise ValueError("Amount must be positive")
            if not date or not category:
                raise ValueError("Date and category are required")

            add_expense(date, category, amount, description)
            month = request.args.get("month", "").strip()
            if month:
                return redirect(url_for("expenses", month=month))
            return redirect(url_for("expenses"))
        except ValueError:
            error = "Invalid input. Please enter a valid date, category, and positive amount."

    month = request.args.get("month", "").strip() or None
    rows = get_all()
    if month:
        rows = [r for r in rows if str(r["date"]).startswith(month)]

    return render_template("expenses.html", expenses=rows, month=month or "", error=error)
