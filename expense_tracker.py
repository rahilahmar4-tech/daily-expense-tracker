
import csv
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path


# ==========================================
# DAILY EXPENSE TRACKER
# ==========================================

DATA_FILE = Path(__file__).parent / "expenses.csv"

FIELDS = ["date", "category", "amount", "note"]


# ==========================================
# PAUSE SCREEN
# ==========================================

def pause():
    input("\nPress Enter to continue...")


# ==========================================
# SAVE EXPENSE
# ==========================================

def save_expense(expense):

    try:
        file_exists = DATA_FILE.exists()

        with DATA_FILE.open(
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=FIELDS
            )

            if not file_exists or DATA_FILE.stat().st_size == 0:
                writer.writeheader()

            writer.writerow(expense)

        print("\nExpense saved successfully!")

    except OSError as error:
        print("\nError saving expense:", error)

    pause()


# ==========================================
# ADD EXPENSE
# ==========================================

def add_expense():

    print("\n========== ADD NEW EXPENSE ==========")

    # Date
    expense_date = input(
        "Enter date (YYYY-MM-DD, blank for today): "
    ).strip()

    if not expense_date:
        expense_date = date.today().isoformat()

    try:
        expense_date = datetime.strptime(
            expense_date,
            "%Y-%m-%d"
        ).date().isoformat()

    except ValueError:
        print("\nInvalid date! Use YYYY-MM-DD.")
        pause()
        return

    # Category
    category = input("Enter category: ").strip()

    if not category:
        print("\nCategory cannot be empty!")
        pause()
        return

    # Amount
    amount_input = input("Enter amount (INR): ").strip()

    if not amount_input:
        print("\nAmount cannot be empty!")
        pause()
        return

    try:
        amount = Decimal(amount_input)

        if not amount.is_finite() or amount <= 0:
            print("\nAmount must be greater than zero!")
            pause()
            return

        amount = amount.quantize(Decimal("0.01"))

    except (InvalidOperation, ValueError):
        print("\nPlease enter a valid amount!")
        pause()
        return

    # Note
    note = input("Enter note (optional): ").strip()

    # Create expense
    expense = {
        "date": expense_date,
        "category": category,
        "amount": str(amount),
        "note": note
    }

    save_expense(expense)


# ==========================================
# MONTHLY SUMMARY
# ==========================================

def monthly_summary():

    print("\n========== MONTHLY SUMMARY ==========")

    month = input(
        "Enter month (YYYY-MM): "
    ).strip()

    # Validate month
    try:
        datetime.strptime(month, "%Y-%m")

    except ValueError:
        print("\nInvalid month! Example: 2026-12")
        pause()
        return

    expenses = []

    # Read CSV file
    try:
        with DATA_FILE.open(
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                if row["date"].startswith(month):
                    expenses.append(row)

    except FileNotFoundError:
        print("\nNo expense records found!")
        pause()
        return

    except (OSError, KeyError, csv.Error) as error:
        print("\nError reading expense file:", error)
        pause()
        return

    # Check expenses
    if not expenses:
        print("\nNo expenses found for this month!")
        pause()
        return

    # Calculate total spending
    total = Decimal("0")

    for row in expenses:
        total += Decimal(row["amount"])

    print("\n===================================")
    print("       MONTHLY EXPENSE REPORT")
    print("===================================")

    print("Month:", month)
    print("Number of expenses:", len(expenses))
    print(f"Total spent: Rs. {total:.2f}")

    # Category-wise spending
    categories = {}

    for row in expenses:

        category = row["category"]
        amount = Decimal(row["amount"])

        if category not in categories:
            categories[category] = Decimal("0")

        categories[category] += amount

    print("\n========== CATEGORY SUMMARY ==========")

    for category, amount in sorted(categories.items()):
        print(f"{category}: Rs. {amount:.2f}")

    # Largest expense
    largest = max(
        expenses,
        key=lambda row: Decimal(row["amount"])
    )

    print("\n========== LARGEST EXPENSE ==========")

    print("Category:", largest["category"])
    print("Amount: Rs.", largest["amount"])
    print("Date:", largest["date"])
    print("Note:", largest["note"])

    # Keep summary visible
    pause()


# ==========================================
# MAIN MENU
# ==========================================

def main():

    while True:

        print("\n======================================")
        print("       DAILY EXPENSE TRACKER")
        print("======================================")

        print("1. Add an expense")
        print("2. View monthly summary")
        print("3. Exit")

        choice = input(
            "\nEnter your choice (1-3): "
        ).strip()

        if choice == "1":

            add_expense()

        elif choice == "2":

            monthly_summary()

        elif choice == "3":

            print("\nThank you for using Daily Expense Tracker!")
            print("Your expenses are saved in expenses.csv.")
            break

        else:

            print("\nInvalid choice!")
            pause()


# ==========================================
# START PROGRAM
# ==========================================

if __name__ == "__main__":
    main()

