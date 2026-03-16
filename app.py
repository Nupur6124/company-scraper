import streamlit as st
import pandas as pd
import io
from backend import run_scraper, run_verifier

st.title("Company Scraping Tool")

uploaded_file = st.file_uploader(
    "Upload Excel File",
    type=["xlsx"]
)

if uploaded_file:

    df = pd.read_excel(uploaded_file)

    st.write("File Preview")
    st.dataframe(df.head())

    st.write("Detected Columns:", df.columns.tolist())

    operation = st.selectbox(
        "Choose Operation",
        [
            "Run Scraper",
            "Run Verifier"
        ]
    )

    if st.button("Run"):

        with st.spinner("Processing..."):

            if operation == "Run Scraper":
                result = run_scraper(df)

            if operation == "Run Verifier":
                result = run_verifier(df)

        st.success("Completed")

        st.write("Rows in result:", len(result))

        st.dataframe(result.head())

        buffer = io.BytesIO()

        with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
            result.to_excel(writer, index=False)

        buffer.seek(0)

        st.download_button(
            label="Download Excel",
            data=buffer,
            file_name="output.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )