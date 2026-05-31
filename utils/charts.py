import plotly.express as px

def category_chart(df):

    chart=px.pie(
        df,
        names="category",
        values="amount",
        title="Expense Categories"
    )

    return chart


def monthly_chart(df):

    chart=px.bar(
        df,
        x="month",
        y="amount",
        title="Monthly Spending"
    )

    return chart