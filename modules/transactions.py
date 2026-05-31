import streamlit as st
import pandas as pd

from models.transaction_model import (
    add_transaction,
    get_transactions,
    delete_transaction
)

from utils.categorizer import categorize


def show_transactions(email):

    st.title("💳 Transaction Management")

    # -------------------------
    # Add Transaction Section
    # -------------------------

    st.subheader("➕ Add New Transaction")

    col1, col2 = st.columns(2)

    with col1:

        amount = st.number_input(
            "Amount",
            min_value=0.0,
            step=1.0
        )

        transaction_type = st.selectbox(
            "Transaction Type",
            ["Income", "Expense"]
        )

    with col2:

        description = st.text_input(
            "Description"
        )

    if st.button("Save Transaction"):

        if description.strip() == "":

            st.warning(
                "Please enter description."
            )

        else:

            category = categorize(description)

            add_transaction({

                "email": email,
                "amount": amount,
                "type": transaction_type,
                "description": description,
                "category": category

            })

            st.success(
                "Transaction Added Successfully"
            )

            st.rerun()

    st.divider()

    # -------------------------
    # Transaction History
    # -------------------------

    st.subheader("📋 Transaction History")

    data = get_transactions(email)

    if len(data) == 0:

        st.info("No Transactions Found")

        return

    df = pd.DataFrame(data)

    # -------------------------
    # Filters
    # -------------------------

    filter_type = st.selectbox(
        "Filter Transactions",
        [
            "All",
            "Income",
            "Expense"
        ]
    )

    if filter_type != "All":

        df = df[
            df["type"] == filter_type
        ]

    # -------------------------
    # Display Table
    # -------------------------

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

    st.divider()

    # -------------------------
    # Delete Transaction
    # -------------------------

    st.subheader("🗑 Delete Transaction")

    transaction_ids = [

        str(row["_id"])

        for row in data

    ]

    selected_id = st.selectbox(

        "Select Transaction",

        transaction_ids

    )

    if st.button("Delete Transaction"):

        delete_transaction(selected_id)

        st.success(
            "Transaction Deleted Successfully"
        )

        st.rerun()