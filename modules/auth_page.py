import streamlit as st

from models.user_model import create_user
from models.user_model import get_user_by_email

from config.auth import (
    hash_password,
    verify_password,
    generate_token
)


def auth_page():

    st.title("💰 Smart Expense Tracker")

    menu = st.radio(
        "Select",
        ["Login", "Register"]
    )

    email = st.text_input("Email")

    password = st.text_input(
        "Password",
        type="password"
    )

    if menu == "Register":

        name = st.text_input("Name")

        if st.button("Register"):

            existing_user = get_user_by_email(email)

            if existing_user:

                st.error(
                    "Email already exists"
                )

                return

            create_user({

                "name": name,

                "email": email,

                "password":
                    hash_password(password)
            })

            st.success(
                "Registration Successful"
            )

    else:

        if st.button("Login"):

            user = get_user_by_email(email)

            if not user:

                st.error(
                    "User Not Found"
                )

                return

            if not verify_password(
                password,
                user["password"]
            ):

                st.error(
                    "Wrong Password"
                )

                return

            token = generate_token(email)

            st.session_state["token"] = token

            st.session_state["email"] = email

            st.session_state["logged_in"] = True

            st.success(
                "Login Successful"
            )

            st.rerun()