import streamlit as st
import pandas as pd
from modules.data_loader import load_data
from modules.data_cleaning import clean_data
from modules.data_visualization import show_charts, show_kpis

st.set_page_config(page_title="Sales Data Analyzer", layout="wide")
st.title("📊 Interactive Sales Data Analyzer")

st.markdown("Upload a CSV or Excel file containing sales data with columns like Date, Category, Product, Sales, Quantity, Profit.")

uploaded_file = st.file_uploader("Upload your sales data (CSV or Excel)", type=["csv", "xlsx", "xls"])

if uploaded_file:
    try:
        df = load_data(uploaded_file)
    except Exception as e:
        st.error(f"Error loading file: {e}")
        st.stop()

    st.write("### Raw Data Preview", df.head())

    if st.button("🧹 Clean & Analyze Data"):
        df = clean_data(df)
        st.success("Data cleaned successfully!")
        st.write("### Cleaned Data", df.head())

        # Sidebar Filters
        st.sidebar.header("🔍 Filter Data")
        df_filtered = df.copy()

        if 'Category' in df.columns:
            categories = st.sidebar.multiselect("Select Category", df['Category'].dropna().unique(), default=list(df['Category'].dropna().unique()))
            if categories:
                df_filtered = df_filtered[df_filtered['Category'].isin(categories)]

        if 'Date' in df.columns:
            df_filtered['Date'] = pd.to_datetime(df_filtered['Date'], errors='coerce')
            min_date = df_filtered['Date'].min().date() if not df_filtered['Date'].isna().all() else None
            max_date = df_filtered['Date'].max().date() if not df_filtered['Date'].isna().all() else None
            if min_date and max_date:
                start_date = st.sidebar.date_input("Start Date", min_date)
                end_date = st.sidebar.date_input("End Date", max_date)
                df_filtered = df_filtered[(df_filtered['Date'] >= pd.Timestamp(start_date)) & (df_filtered['Date'] <= pd.Timestamp(end_date))]

        # KPIs + Charts
        show_kpis(df_filtered)
        show_charts(df_filtered)
else:
    st.info("Please upload a CSV or Excel file to begin.")