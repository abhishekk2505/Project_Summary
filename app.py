
import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Excel Assistant",
    page_icon="📊",
    layout="wide"
)

# Application title
st.title("📊Excel Assistant")

st.write("Upload your Excel file and ask questions about your data.")

# Excel upload
uploaded_file = st.file_uploader(
    "Upload your Excel file",
    type=["xlsx", "xls", "xlsb"]
)

if uploaded_file is not None:

    # Read Excel file
    df = pd.read_excel(uploaded_file)

    st.success("Excel file uploaded successfully!")

    # Display data information
    st.subheader("📋 Data Overview")

    col1, col2 = st.columns(2)

    col1.metric("Total Rows", len(df))
    col2.metric("Total Columns", len(df.columns))

    # Display column names
    st.subheader("Column Names")
    st.write(df.columns.tolist())

    # Display preview
    st.subheader("Data Preview")
    st.dataframe(df.head(10), use_container_width=True)

    # Question input
    st.subheader("💬 Ask Your Question")

    question = st.text_input(
        "What would you like to know about your Excel data?"
    )

    if st.button("Ask AI"):
        if question:
            st.info("Your question: " + question)
            st.write("Next, we will connect this to Ollama.")

else:
    st.info("Please upload an Excel file to get started.")
