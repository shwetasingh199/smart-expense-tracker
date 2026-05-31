from config.db import transactions
from bson import ObjectId


def add_transaction(data):

    return transactions.insert_one(data)


def get_transactions(email):

    return list(
        transactions.find(
            {"email": email}
        )
    )


def delete_transaction(transaction_id):

    return transactions.delete_one(
        {
            "_id": ObjectId(transaction_id)
        }
    )


def get_total_income(email):

    data = list(
        transactions.find(
            {
                "email": email,
                "type": "Income"
            }
        )
    )

    return sum(
        item["amount"]
        for item in data
    )


def get_total_expense(email):

    data = list(
        transactions.find(
            {
                "email": email,
                "type": "Expense"
            }
        )
    )

    return sum(
        item["amount"]
        for item in data
    )