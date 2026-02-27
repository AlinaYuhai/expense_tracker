from tracker import add_transaction
from stats import calculate_balance, show_statistics


def menu():
    while True:
        print("==== EXPENSE TRACKER ====")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. Show Balance")
        print("4. Show Statistics")
        print("5. Exit")

        choice = input("Choose an action: ")

        if choice == "1":
            add_transaction("income")
        elif choice == "2":
            add_transaction("expense")
        elif choice == "3":
            calculate_balance()
        elif choice == "4":
            show_statistics()
        elif choice == "5":
            print("Exiting the program.")
            break
        else:
            print("Invalid input.\n")


if __name__ == "__main__":
    menu()
