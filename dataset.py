import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="DataLens | Dataset Analysis",
    page_icon="D",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>
    .main {
        background-color: #f7f8fa;
    }

    h1 {
        color: #202938;
        font-size: 30px !important;
        font-weight: 650;
    }

    h2, h3 {
        color: #263445;
    }

    div[data-testid="stMetric"] {
        background: white;
        padding: 20px;
        border: 1px solid #e5e7eb;
        border-radius: 10px;
    }

    section[data-testid="stSidebar"] {
        background-color: #eef1f5;
    }
</style>
""", unsafe_allow_html=True)


# Sidebar
with st.sidebar:
    st.title("DataLens")
    st.caption("DATA ANALYSIS WORKSPACE")
    st.divider()

    st.subheader("Upload Dataset")
    uploaded_file = st.file_uploader(
        "Select a CSV file",
        type=["csv"]
    )

    st.divider()
    st.caption("Dataset Analysis Tool")
    st.caption("Version 1.0")


# Main page
st.title("Dataset Overview")
st.write(
    "Upload and explore your dataset through "
    "a simple data analysis interface."
)

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        st.success("Dataset loaded successfully.")

        # KPI section
        st.subheader("Dataset Summary")

        total_rows, total_columns = df.shape
        total_nulls = int(df.isnull().sum().sum())
        duplicate_rows = int(df.duplicated().sum())

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Total Records", f"{total_rows:,}")
        c2.metric("Total Columns", total_columns)
        c3.metric("Missing Values", total_nulls)
        c4.metric("Duplicate Rows", duplicate_rows)

        st.divider()

        # Dataset preview
        st.subheader("Data Preview")
        st.caption("Displaying the first 10 records.")

        st.dataframe(
            df.head(10),
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        # Missing value analysis
        st.subheader("Missing Value Analysis")

        missing = df.isnull().sum()
        missing_percentage = (missing / len(df) * 100) if len(df) else missing * 0

        missing_df = pd.DataFrame({
            "Column": missing.index,
            "Missing Values": missing.values,
            "Missing Percentage": missing_percentage.values
        })

        missing_df = missing_df[
            missing_df["Missing Values"] > 0
        ]

        if missing_df.empty:
            st.info("No missing values found in the dataset.")
        else:
            st.dataframe(
                missing_df,
                use_container_width=True,
                hide_index=True
            )

            fig, ax = plt.subplots(figsize=(9, 3.5))
            ax.bar(
                missing_df["Column"],
                missing_df["Missing Values"]
            )
            ax.set_ylabel("Number of Missing Values")
            ax.set_title("Missing Values by Column")
            ax.tick_params(axis="x", rotation=35)
            fig.tight_layout()

            st.pyplot(fig)
            plt.close(fig)

        st.divider()

        # Column information
        st.subheader("Column Information")

        info_df = pd.DataFrame({
            "Column": df.columns,
            "Data Type": df.dtypes.astype(str).values,
            "Non-Null Count": df.notnull().sum().values
        })

        st.dataframe(
            info_df,
            use_container_width=True,
            hide_index=True
        )

    except Exception as e:
        st.error(f"Unable to read the dataset: {e}")

else:
    st.info("Upload a CSV file from the sidebar to get started.")