import csv
from datetime import datetime

FILE_NAME = "data.csv"


def add_transaction(transaction_type):
    date = datetime.now().strftime("%Y-%m-%d")

    category = input("Enter the category: ")
    amount = float(input("Enter the amount: "))
    description = input("Enter the description: ")

    with open(FILE_NAME, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([date, transaction_type, category, amount, description])

    print("Transaction added!\n")


def read_transactions():
    transactions = []

    with open(FILE_NAME, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["amount"] = float(row["amount"])
            transactions.append(row)

    return transactions
