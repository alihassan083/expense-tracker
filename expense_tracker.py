# Expense Tracker - Python Practice Project
# A simple command line app to track daily expenses.
# I built this while learning Python to practice functions, loops,
# dictionaries, lists, JSON file handling, and input validation.

import json
import os
from datetime import datetime

# File where expenses will be saved
DATA_FILE = "expenses.json"


def load_expenses():
    # Load expenses from JSON file if it exists
    # If file does not exist, return an empty list
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        # If file is corrupted or empty, start fresh
        return []


def save_expenses(expenses):
    # Save the list of expenses to JSON file
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)


def is_valid_date(date_text):
    # Check if date is in YYYY-MM-DD format
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def add_expense(expenses):
    # Ask user for expense details and add to list
    print("\n--- Add New Expense ---")

    # Get date with validation
    while True:
        date = input("Enter date (YYYY-MM-DD): ").strip()
        if is_valid_date(date):
            break
        print("Invalid date format. Please use YYYY-MM-DD, for example 2026-11-30")

    # Get category - cannot be empty
    while True:
        category = input("Enter category (Food, Transport, Bills, etc.): ").strip()
        if category:
            break
        print("Category cannot be empty.")

    # Get amount with validation - must be a positive number
    while True:
        amount_text = input("Enter amount: ").strip()
        try:
            amount = float(amount_text)
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            break
        except ValueError:
            print("Invalid amount. Please enter a number, for example 500 or 250.50")

    # Get note - optional
    note = input("Enter note (optional): ").strip()

    # Create expense as a dictionary
    expense = {
        "date": date,
        "category": category,
        "amount": amount,
        "note": note
    }

    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added successfully!")


def view_expenses(expenses):
    # Show all expenses in a simple list
    print("\n--- All Expenses ---")
    if not expenses:
        print("No expenses found yet.")
        return
    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. {expense['date']} | {expense['category']} | {expense['amount']:.2f} | {expense['note']}")


def total_by_category(expenses):
    # Calculate total spent in each category using a dictionary
    print("\n--- Total by Category ---")
    if not expenses:
        print("No expenses found yet.")
        return
    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]
    for category, total in totals.items():
        print(f"{category}: {total:.2f}")


def monthly_total(expenses):
    # Calculate total for a specific month (YYYY-MM)
    print("\n--- Monthly Total ---")
    month = input("Enter month (YYYY-MM), for example 2026-11: ").strip()
    total = 0
    count = 0
    for expense in expenses:
        # expense date starts with YYYY-MM
        if expense["date"].startswith(month):
            total += expense["amount"]
            count += 1
    if count == 0:
        print(f"No expenses found for {month}.")
    else:
        print(f"Total for {month}: {total:.2f} from {count} expense(s).")


def main():
    # Main menu loop
    expenses = load_expenses()
    print("Welcome to Expense Tracker!")

    while True:
        print("\n===== Expense Tracker Menu =====")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Total by category")
        print("4. Monthly total")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            total_by_category(expenses)
        elif choice == "4":
            monthly_total(expenses)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


# Run the program only when this file is executed directly
if __name__ == "__main__":
    main()
