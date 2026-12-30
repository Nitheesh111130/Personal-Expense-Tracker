import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"
FIELDNAMES = ["date", "category", "description", "amount"]


def create_file_if_missing():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()


def load_expenses():
    create_file_if_missing()
    expenses = []
    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            expenses.append({
                "date": row["date"],
                "category": row["category"],
                "description": row["description"],
                "amount": float(row["amount"]),
            })
    return expenses


def save_expense(date, category, description, amount):
    create_file_if_missing()
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writerow({
            "date": date,
            "category": category,
            "description": description,
            "amount": f"{amount:.2f}",
        })


def print_table(expenses):
    if len(expenses) == 0:
        print("No expenses found.")
        return

    print()
    print(f"{'Date':<12} {'Category':<15} {'Description':<28} {'Amount':>10}")
    print("-" * 68)
    for item in expenses:
        print(
            f"{item['date']:<12} "
            f"{item['category']:<15} "
            f"{item['description']:<28} "
            f"{item['amount']:>10.2f}"
        )
    print("-" * 68)


def add_expense():
    print("\n--- Add Expense ---")

    while True:
        date_text = input("Enter date (YYYY-MM-DD): ").strip()
        try:
            parsed_date = datetime.strptime(date_text, "%Y-%m-%d")
            date_text = parsed_date.strftime("%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD format.")

    while True:
        category = input("Enter category: ").strip()
        if category != "":
            break
        print("Category cannot be empty.")

    while True:
        description = input("Enter description: ").strip()
        if description != "":
            break
        print("Description cannot be empty.")

    while True:
        amount_text = input("Enter amount: ").strip()
        try:
            amount = float(amount_text)
            if amount < 0:
                print("Amount cannot be negative.")
            else:
                break
        except ValueError:
            print("Invalid amount. Please enter a number.")

    save_expense(date_text, category, description, amount)
    print("Expense saved successfully!")


def view_expenses():
    print("\n--- All Expenses ---")
    expenses = load_expenses()
    print_table(expenses)


def filter_expenses():
    print("\n--- Filter Expenses ---")
    print("1. Filter by Category")
    print("2. Filter by Month")
    choice = input("Enter choice (1 or 2): ").strip()

    expenses = load_expenses()
    filtered = []

    if choice == "1":
        category = input("Enter category name: ").strip().lower()
        for item in expenses:
            if item["category"].lower() == category:
                filtered.append(item)
        print_table(filtered)
    elif choice == "2":
        month = input("Enter month (YYYY-MM): ").strip()
        try:
            parsed_month = datetime.strptime(month, "%Y-%m")
            month = parsed_month.strftime("%Y-%m")
        except ValueError:
            print("Invalid month. Please use YYYY-MM format.")
            return
        for item in expenses:
            if item["date"].startswith(month):
                filtered.append(item)
        print_table(filtered)
    else:
        print("Invalid choice. Please enter 1 or 2.")


def expense_summary():
    print("\n--- Expense Summary ---")
    expenses = load_expenses()

    if len(expenses) == 0:
        print("No expenses found.")
        return

    category_totals = {}
    grand_total = 0.0
    biggest = expenses[0]

    for item in expenses:
        category = item["category"]
        amount = item["amount"]

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

        grand_total += amount

        if amount > biggest["amount"]:
            biggest = item

    print("\nSpending by Category:")
    print(f"{'Category':<18} {'Total':>10}")
    print("-" * 29)
    for category, total in category_totals.items():
        print(f"{category:<18} {total:>10.2f}")
    print("-" * 29)
    print(f"{'Grand Total':<18} {grand_total:>10.2f}")

    print("\nBiggest Single Expense:")
    print(f"Date:        {biggest['date']}")
    print(f"Category:    {biggest['category']}")
    print(f"Description: {biggest['description']}")
    print(f"Amount:      {biggest['amount']:.2f}")


def main():
    create_file_if_missing()

    while True:
        print("\n=== Personal Expense Tracker ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            expense_summary()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 5.")


if __name__ == "__main__":
    main()
