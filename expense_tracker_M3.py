import csv
import os
from datetime import date as dt_date

EXPENSE_FILE = "expenses.csv"
VALID_CATEGORIES = ["Food", "Transportation", "Entertainment", "Utilities", "Other"]


# -------------------------------------------------------
# initialize_data(filename)
# Creates file if needed and loads existing expenses
# Returns: (expenses_list, category_totals_dict, total_amount)
# -------------------------------------------------------
def initialize_data(filename):
    expenses = []
    category_totals = {cat: 0.0 for cat in VALID_CATEGORIES}
    total = 0.0

    # If file doesn't exist, create it with a header row
    if not os.path.exists(filename):
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])
        return expenses, category_totals, total

    # File exists → read existing rows
    with open(filename, "r", newline="") as file:
        reader = csv.reader(file)
        header = next(reader, None)  # skip header if present

        for row in reader:
            if len(row) != 4:
                continue  # skip malformed rows

            exp_date, category, amount_text, description = row

            try:
                amount = float(amount_text)
            except ValueError:
                continue  # skip invalid amounts

            total += amount
            if category in category_totals:
                category_totals[category] += amount
            else:
                # In case there is an unexpected category in file
                category_totals[category] = category_totals.get(category, 0.0) + amount

            expenses.append({
                "date": exp_date,
                "category": category,
                "amount": amount,
                "description": description
            })

    return expenses, category_totals, total


# -------------------------------------------------------
# add_expense(description, amount_text, category, total,
#             expense_date, category_totals, filename)
#
# Validates inputs, updates totals, writes to file,
# and returns the new total.
# -------------------------------------------------------
def add_expense(description, amount_text, category, total,
                expense_date=None, category_totals=None,
                filename=EXPENSE_FILE):

    if category_totals is None:
        category_totals = {}

    # If no date is provided, use today's date
    if not expense_date:
        expense_date = dt_date.today().strftime("%m/%d/%Y")

    # Validate description
    if len(description.strip()) == 0:
        print("\nInvalid description. Expense not added.")
        print(f"Running total: ${total:.2f}")
        return total

    # Validate amount (numeric using replace rule)
    if not amount_text.replace('.', '', 1).isdigit():
        print("\nInvalid amount (not a number). Expense not added.")
        print(f"Running total: ${total:.2f}")
        return total

    amount = float(amount_text)
    if amount <= 0:
        print("\nInvalid amount (must be > 0). Expense not added.")
        print(f"Running total: ${total:.2f}")
        return total

    # Validate category
    if category not in VALID_CATEGORIES:
        print("\nInvalid category. Expense not added.")
        print(f"Running total: ${total:.2f}")
        return total

    # Valid expense → update totals
    total += amount
    if category in category_totals:
        category_totals[category] += amount
    else:
        category_totals[category] = amount

    # Save immediately to file
    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([expense_date, category, f"{amount:.2f}", description])

    # Feedback to user
    print(f"\nExpense added: {description} (${amount:.2f}) in category {category}")
    print(f"Date: {expense_date}")
    print(f"Running total: ${total:.2f}")

    # Conditional feedback rules (from Milestone 2)
    if category == "Food" and amount > 20:
        print("That’s a big Food expense—consider meal planning.")
    elif category == "Transportation" and amount < 5:
        print("Nice—low-cost trip!")
    elif category == "Entertainment" and amount > 50:
        print("Wow, big entertainment day! Hope it was worth it!")

    return total


# -------------------------------------------------------
# view_summary(total, category_totals)
# Shows totals by category and overall total
# -------------------------------------------------------
def view_summary(total, category_totals):
    print("\n--- Expense Summary ---")
    for category in VALID_CATEGORIES:
        cat_total = category_totals.get(category, 0.0)
        print(f"{category}: ${cat_total:.2f}")

    print(f"Total: ${total:.2f}")

    # Optional extra insight: highest category
    if total > 0:
        highest_category = max(category_totals, key=category_totals.get)
        print(f"\nHighest spending category: {highest_category} (${category_totals[highest_category]:.2f})")
    else:
        print("\nNo expenses recorded yet.")


# -------------------------------------------------------
# main()
# Menu controller that calls other functions
# -------------------------------------------------------
def main():
    print("Welcome to the Personal Expense Tracker!")
    print("----------------------------------------")

    # Load existing data from file (or create new file)
    expenses, category_totals, total = initialize_data(EXPENSE_FILE)

    while True:
        print("\n1) Add a new expense")
        print("2) View summary")
        print("3) Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            expense_date = input("\nEnter date (MM/DD/YYYY) or press Enter for today: ").strip()
            description = input("Enter description: ").strip()
            amount_text = input("Enter amount: ").strip()
            category = input("Enter category (Food/Transportation/Entertainment/Utilities/Other): ").strip().capitalize()

            total = add_expense(
                description,
                amount_text,
                category,
                total,
                expense_date,
                category_totals,
                EXPENSE_FILE
            )

        elif choice == "2":
            view_summary(total, category_totals)

        elif choice == "3":
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid choice. Please select 1, 2, or 3.")


# Start the program
if __name__ == "__main__":
    main()
