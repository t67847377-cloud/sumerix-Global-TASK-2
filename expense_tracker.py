import csv
import os
FILE_NAME = "expenses.csv"
# Add Expense
def add_expense():
    desc = input("Enter expense description: ")
    amount = float(input("Enter amount: "))
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([desc, amount])
    print("Expense added successfully!")
# View Expenses
def view_expenses():
    if not os.path.exists(FILE_NAME):
        print("No expenses found.")
        return
    print("\n--- Expense List ---")
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(f"Description: {row[0]}, Amount: ₹{row[1]}")
# View Total Spent
def total_spent():
    total = 0
    if not os.path.exists(FILE_NAME):
        print("No expenses found.")
        return
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            total += float(row[1])
    print(f"\nTotal Amount Spent: ₹{total}")
# Main Menu
while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total Spent")
    print("4. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_spent()
    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice. Try again.")