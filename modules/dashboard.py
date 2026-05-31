import streamlit as st
import pandas as pd
import plotly.express as px

from models.transaction_model import get_transactions
from models.budget_model import get_budget


def show_dashboard(email):

    st.title("📊 Smart Expense Dashboard")

    data = get_transactions(email)

    if len(data) == 0:

        st.warning(
            "No Transactions Found"
        )

        return

    df = pd.DataFrame(data)

    total_income = df[
        df["type"] == "Income"
    ]["amount"].sum()

    total_expense = df[
        df["type"] == "Expense"
    ]["amount"].sum()

    balance = total_income - total_expense

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "💰 Income",
        f"₹{total_income:,.2f}"
    )

    col2.metric(
        "💸 Expense",
        f"₹{total_expense:,.2f}"
    )

    col3.metric(
        "🏦 Balance",
        f"₹{balance:,.2f}"
    )

    budget_data = get_budget(email)

    if budget_data:

        budget = budget_data["budget"]

        usage = (total_expense / budget) * 100 if budget > 0 else 0

        st.subheader("Budget Utilization")

        st.progress(
            min(int(usage), 100)
        )

        st.write(
            f"{usage:.1f}% of Budget Used"
        )

        if usage > 80:

            st.warning(
                "⚠️ Budget usage crossed 80%"
            )

    st.divider()

    expense_df = df[
        df["type"] == "Expense"
    ]

    if not expense_df.empty:

        st.subheader(
            "Expense Distribution"
        )

        fig = px.pie(
            expense_df,
            names="category",
            values="amount",
            hole=0.4
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )