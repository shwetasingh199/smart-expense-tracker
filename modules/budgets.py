import streamlit as st

from models.budget_model import (
    save_budget,
    get_budget
)


def show_budget(email):

    st.title("💰 Budget Manager")

    current_budget = get_budget(email)

    default_budget = 0

    if current_budget:

        default_budget = current_budget["budget"]

    budget = st.number_input(

        "Monthly Budget",

        min_value=0,

        value=int(default_budget)

    )

    if st.button("Save Budget"):

        save_budget({

            "email": email,

            "budget": budget

        })

        st.success(
            "Budget Saved"
        )

        st.rerun()

    if current_budget:

        st.metric(

            "Current Budget",

            f"₹{current_budget['budget']:,.0f}"

        )