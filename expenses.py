expenses = []

def add_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    note = input("Enter note: ")
    expenses.append({"amount": amount, "category": category, "note": note})
    print("Expense added!\n")

def view_expenses():
    if not expenses:
        print("No expenses recorded.\n")
        return
    print("\n--- All Expenses ---")
    for i, exp in enumerate(expenses, 1):
        print(f"{i}. ₹{exp['amount']} | {exp['category']} | {exp['note']}")
    print()

def total_spent():
    total = sum(exp["amount"] for exp in expenses)
    print(f"Total Spent: ₹{total}\n")

def menu():
    while True:
        print("------ Expense Tracker ------")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total Spent")
        print("4. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_spent()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    menu()
