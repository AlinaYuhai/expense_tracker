import matplotlib.pyplot as plt
from tracker import read_transactions


def calculate_balance():
    transactions = read_transactions()
    income = 0
    expense = 0

    for t in transactions:
        if t["type"] == "income":
            income += t["amount"]
        else:
            expense += t["amount"]

    balance = income - expense

    print(f"Income: {income}")
    print(f"Expence: {expense}")
    print(f"Balance: {balance}\n")


def show_statistics():
    transactions = read_transactions()
    categories = {}
    
    for t in transactions:
        if t["type"] == "expense":
            category = t["category"]
            categories[category] = categories.get(category, 0) + t["amount"]

    if not categories:
        print("There is no data to display.")
        return

    plt.bar(categories.keys(), categories.values())
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.title("Expenses by Category")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
