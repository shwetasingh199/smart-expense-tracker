from config.db import users


def create_user(user_data):

    return users.insert_one(user_data)


def get_user_by_email(email):

    return users.find_one({
        "email": email
    })