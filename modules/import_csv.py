import streamlit as st
import pandas as pd

def import_csv():

    st.title("📂 CSV Import")

    uploaded_file = st.file_uploader(
        "Upload CSV",
        type=["csv"]
    )

    if uploaded_file:

        df = pd.read_csv(
            uploaded_file
        )

        st.dataframe(df)