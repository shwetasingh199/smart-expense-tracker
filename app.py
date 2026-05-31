import streamlit as st

from modules.dashboard import show_dashboard
from modules.transactions import show_transactions
from modules.budgets import show_budget
from modules.reports import show_reports
from modules.import_csv import import_csv
from modules.auth_page import auth_page

st.set_page_config(
    page_title="Expense Tracker",
    layout="wide"
)

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if not st.session_state["logged_in"]:

    auth_page()

else:

    menu = st.sidebar.selectbox(
        "Navigation",
        [
            "Dashboard",
            "Transactions",
            "Budget",
            "Reports",
            "Import CSV",
            "Logout"
        ]
    )

    if menu == "Dashboard":

        show_dashboard(
            st.session_state["email"]
        )

    elif menu == "Transactions":

        show_transactions(
            st.session_state["email"]
        )

    elif menu == "Budget":

        show_budget(
            st.session_state["email"]
        )

    elif menu == "Reports":

        show_reports(
            st.session_state["email"]
        )

    elif menu == "Import CSV":

        import_csv()

    elif menu == "Logout":

        st.session_state.clear()

        st.rerun()