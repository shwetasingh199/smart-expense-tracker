from config.db import budgets


def save_budget(data):

    existing = budgets.find_one(
        {
            "email": data["email"]
        }
    )

    if existing:

        budgets.update_one(
            {
                "email": data["email"]
            },
            {
                "$set": data
            }
        )

    else:

        budgets.insert_one(data)


def get_budget(email):

    return budgets.find_one(
        {
            "email": email
        }
    )