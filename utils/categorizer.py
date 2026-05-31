def categorize(description):

    if not description:
        return "Others"

    text = description.strip().lower()

    categories = {

        "Food": [
            "zomato",
            "swiggy",
            "food",
            "restaurant",
            "pizza",
            "burger",
            "cafe"
        ],

        "Travel": [
            "uber",
            "ola",
            "flight",
            "train",
            "metro",
            "bus",
            "fuel"
        ],

        "Shopping": [
            "amazon",
            "flipkart",
            "shopping",
            "myntra"
        ],

        "Education": [
            "udemy",
            "coursera",
            "book",
            "course",
            "education"
        ],

        "Bills": [
            "electricity",
            "water",
            "internet",
            "wifi",
            "mobile recharge"
        ],

        "Salary": [
            "salary",
            "paycheck",
            "income"
        ]
    }

    for category, keywords in categories.items():

        for keyword in keywords:

            if keyword in text:
                return category

    return "Others"