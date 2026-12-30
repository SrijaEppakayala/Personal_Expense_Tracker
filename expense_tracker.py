
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"


# Create file if it does not exist
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Description", "Amount"])


# Add new expense
def add_expense():
    date = datetime.now().strftime("%d-%m-%Y")

    category = input("Enter category: ")
    description = input("Enter description: ")

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, description, amount])

    print("Expense added successfully!")


# View all expenses
def view_expenses():
    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)

        print("\n----- ALL EXPENSES -----")

        found = False

        for row in reader:
            print(
                f"Date: {row[0]} | "
                f"Category: {row[1]} | "
                f"Description: {row[2]} | "
                f"Amount: Rs.{row[3]}"
            )
            found = True

        if not found:
            print("No expenses recorded.")


# Calculate total expenses
def total_expenses():
    total = 0

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            total += float(row[3])

    print(f"\nTotal Expenses: Rs.{total:.2f}")


# Search expenses by category
def search_expenses():
    search_category = input("Enter category to search: ").strip().lower()

    found = False

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)

        print("\n----- SEARCH RESULTS -----")

        for row in reader:
            if row[1].lower() == search_category:
                print(row)
                found = True

    if not found:
        print("No expenses found in this category.")


# Main menu
def main():
    create_file()

    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Calculate Total Expenses")
        print("4. Search Expenses")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expenses()

        elif choice == "4":
            search_expenses()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


# Run application
if __name__ == "__main__":
    main()
