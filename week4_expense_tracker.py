Original file is located at
    https://colab.research.google.com/drive/1RF00Dfj_X-naTs9zq7BscUmpjqudaK55
"""

import csv

FILE_NAME = "expenses.csv"

sample_data = [
    ["2026-11-01", "Food", 140],
    ["2026-11-02", "Transport", 60],
    ["2026-11-04", "Groceries", 320],
    ["2026-11-05", "Food", 180],
    ["2026-11-07", "Stationery", 150],
    ["2026-11-09", "Transport", 80],
    ["2026-11-11", "Mobile", 299],
    ["2026-11-13", "Food", 210],
    ["2026-11-15", "Groceries", 410],
    ["2026-11-17", "Transport", 75],
    ["2026-11-19", "Food", 160],
    ["2026-11-21", "Stationery", 220],
    ["2026-11-24", "Misc", 250],
    ["2026-11-26", "Food", 190],
    ["2026-11-28", "Transport", 90],
]

with open(FILE_NAME, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Date", "Category", "Amount"])
    writer.writerows(sample_data)

print("Saved", len(sample_data), "sample expenses to", FILE_NAME)


---


import csv
import os

FILE_NAME = "expenses.csv"

def load_expenses():
    expenses = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                expenses.append({
                    "date": row["Date"],
                    "category": row["Category"],
                    "amount": float(row["Amount"])
                })
    return expenses

def save_expenses(expenses):
    with open(FILE_NAME, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Category", "Amount"])
        for item in expenses:
            writer.writerow([item["date"], item["category"], item["amount"]])

def add_expense(expenses):
    date = input("Enter date (YYYY-MM-DD): ").strip()
    category = input("Enter category (Food/Transport/Groceries/etc.): ").strip()
    try:
        amount = float(input("Enter amount (Rs.): "))
        if amount <= 0:
            print("Amount must be greater than 0.")
            return
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    expenses.append({
        "date": date,
        "category": category,
        "amount": amount
    })
    save_expenses(expenses)
    print("Expense added and saved to", FILE_NAME)

def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n--- All Expenses ---")
    for i, item in enumerate(expenses, start=1):
        print(f"{i}. {item['date']} | {item['category']} | Rs. {item['amount']:.2f}")

def category_totals(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    totals = {}
    for item in expenses:
        cat = item["category"]
        amt = item["amount"]
        if cat in totals:
            totals[cat] += amt
        else:
            totals[cat] = amt

    print("\n--- Total Spent Per Category ---")
    for cat, amt in totals.items():
        print(f"{cat}: Rs. {amt:.2f}")

def monthly_summary(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return

    total_spent = 0.0
    totals = {}
    unique_dates = set()

    for item in expenses:
        amt = item["amount"]
        cat = item["category"]
        total_spent += amt
        unique_dates.add(item["date"])
        if cat in totals:
            totals[cat] += amt
        else:
            totals[cat] = amt

    highest_cat = ""
    highest_amt = 0.0
    for cat, amt in totals.items():
        if amt > highest_amt:
            highest_amt = amt
            highest_cat = cat

    avg_month = total_spent / 30
    avg_active_day = total_spent / len(unique_dates)

    print("\n--- Monthly Summary (November 2026) ---")
    print("Total entries:", len(expenses))
    print(f"Total spent: Rs. {total_spent:.2f}")
    print(f"Highest category: {highest_cat} (Rs. {highest_amt:.2f})")
    print(f"Average per day (30-day month): Rs. {avg_month:.2f}")
    print(f"Average per spending day ({len(unique_dates)} days): Rs. {avg_active_day:.2f}")

expenses = load_expenses()
print("Loaded", len(expenses), "expenses from", FILE_NAME)

while True:
    print("\n--- Expense Tracker Menu ---")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Total Per Category")
    print("4. Monthly Summary")
    print("5. Exit")

    choice = input("Enter choice (1-5): ").strip()

    if choice == "1":
        add_expense(expenses)
    elif choice == "2":
        view_expenses(expenses)
    elif choice == "3":
        category_totals(expenses)
    elif choice == "4":
        monthly_summary(expenses)
    elif choice == "5":
        save_expenses(expenses)
        print("Saved", len(expenses), "expenses. Exiting.")
        break
    else:
        print("Invalid choice. Enter 1 to 5.")


---


with open("expenses.csv", "r") as f:
    print(f.read())
