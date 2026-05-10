from database import create_database
from transactions import add_transaction, view_transactions, get_balance

print("=== Budget Tracker App ===")

create_database()

while True:
    print("\n1. Add Transaction")
    print("2. View Transactions")
    print("3. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        category = input("Enter category: ")

        while True:
            try:
                amount = float(input("Enter amount (+income, -expense): "))
                break
            except ValueError:
                print("Please enter digits only (example: 40 or -25)")

        date = input("Enter date (YYYY-MM-DD): ")
        description = input("Enter description: ")

        add_transaction(category, amount, date, description)
        print("Transaction added")

    elif choice == "2":
        print("\nTransactions:\n")
        view_transactions()
        get_balance()

    elif choice == "3":
        print("Goodbye")
        break

    else:
        print("Invalid option, try again")