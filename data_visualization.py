import streamlit as st
import pandas as pd
import plotly.express as px

def show_kpis(df: pd.DataFrame):
    sales_col = None
    for candidate in ['Sales', 'sales', 'Amount', 'Total']:
        if candidate in df.columns:
            sales_col = candidate
            break

    total_sales = df[sales_col].sum() if sales_col is not None else None
    avg_sales = df[sales_col].mean() if sales_col is not None else None
    total_orders = len(df)

    c1, c2, c3 = st.columns(3)
    c1.metric("💰 Total Sales", f"{total_sales:,.2f}" if total_sales is not None else "N/A")
    c2.metric("📊 Average Sale", f"{avg_sales:,.2f}" if avg_sales is not None else "N/A")
    c3.metric("🧾 Total Orders", f"{total_orders}")

def show_charts(df: pd.DataFrame):
    st.subheader("📅 Sales Over Time")
    if 'Date' in df.columns:
        df = df.copy()
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
        date_df = df.dropna(subset=['Date'])
        if not date_df.empty:
            # pick a sales column
            sales_col = None
            for candidate in ['Sales', 'sales', 'Amount', 'Total']:
                if candidate in df.columns:
                    sales_col = candidate
                    break
            if sales_col is None:
                st.info('No numeric Sales column found for time series.')
            else:
                timeseries = date_df.groupby('Date')[sales_col].sum().reset_index()
                fig = px.line(timeseries, x='Date', y=sales_col, title='Sales Over Time')
                st.plotly_chart(fig, use_container_width=True)
        else:
            st.info('No valid dates to plot.')
    else:
        st.info('Date column not found.')

    st.subheader("🏷️ Sales by Category")
    if 'Category' in df.columns:
        sales_col = None
        for candidate in ['Sales', 'sales', 'Amount', 'Total']:
            if candidate in df.columns:
                sales_col = candidate
                break
        if sales_col is None:
            st.info('No numeric Sales column found for category chart.')
        else:
            cat_df = df.groupby('Category')[sales_col].sum().reset_index().sort_values(sales_col, ascending=False)
            fig2 = px.bar(cat_df, x='Category', y=sales_col, title='Sales by Category')
            st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info('Category column not found.')