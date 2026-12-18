import streamlit as st
import pandas as pd

# App title
st.title("📊 Dataset Analyzer")
st.write("Upload your CSV dataset to analyze it.")

# Upload dataset
uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    # Read dataset
    df = pd.read_csv(uploaded_file)

    st.success("Dataset uploaded successfully!")

    # Dataset overview
    st.header("1. Dataset Overview")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Rows", df.shape[0])

    with col2:
        st.metric("Total Columns", df.shape[1])

    # Display first 10 rows
    st.header("2. First 10 Rows")

    st.dataframe(df.head(10))

    # Null value analysis
    st.header("3. Null Value Analysis")

    null_values = df.isnull().sum()

    st.write("Null values in each column:")
    st.dataframe(
        null_values.reset_index().rename(
            columns={"index": "Column", 0: "Null Count"}
        )
    )

    total_nulls = df.isnull().sum().sum()

    st.metric("Total Null Values", int(total_nulls))

    # Dataset information
    st.header("4. Dataset Information")

    st.write("Column Names:")
    st.write(list(df.columns))

    st.write("Data Types:")
    st.write(df.dtypes.astype(str))

    st.success("Dataset Analysis Completed!")

else:
    st.info("Please upload a CSV dataset to begin.")