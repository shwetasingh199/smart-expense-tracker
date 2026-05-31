import streamlit as st
import pandas as pd
import plotly.express as px

from models.transaction_model import get_transactions


def show_reports(email):

    st.title("📈 Reports")

    data = get_transactions(email)

    if len(data) == 0:

        st.warning(
            "No Data Found"
        )

        return

    df = pd.DataFrame(data)

    st.subheader("Transaction Report")

    st.dataframe(

        df[
            [
                "amount",
                "type",
                "description",
                "category"
            ]
        ],

        use_container_width=True
    )

    summary = (

        df.groupby("type")["amount"]

        .sum()

        .reset_index()

    )

    fig = px.bar(

        summary,

        x="type",

        y="amount",

        title="Income vs Expense"

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    expense_df = df[
        df["type"] == "Expense"
    ]

    if not expense_df.empty:

        pie = px.pie(

            expense_df,

            names="category",

            values="amount"

        )

        st.plotly_chart(
            pie,
            use_container_width=True
        )