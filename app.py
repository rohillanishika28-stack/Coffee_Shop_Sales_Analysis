import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Coffee Shop Sales Dashboard", layout="wide")

st.title("☕ Coffee Shop Sales Analysis")
st.write("An interactive dashboard to explore coffee shop sales.")

df = pd.read_excel("Coffee Shop Sales.xlsx", engine="openpyxl")

df["Revenue"] = df["transaction_qty"] * df["unit_price"]
df["transaction_date"] = pd.to_datetime(df["transaction_date"])

st.sidebar.header("Filters")

locations = ["All"] + sorted(df["store_location"].dropna().unique().tolist())
location = st.sidebar.selectbox("Select Store Location", locations)

if location != "All":
    df = df[df["store_location"] == location]

col1, col2, col3 = st.columns(3)

col1.metric("Total Revenue", f"${df['Revenue'].sum():,.2f}")
col2.metric("Total Transactions", f"{df['transaction_id'].nunique():,}")
col3.metric("Total Items Sold", f"{df['transaction_qty'].sum():,}")

st.subheader("Revenue by Product Category")
category_sales = df.groupby("product_category")["Revenue"].sum()
st.bar_chart(category_sales)

st.subheader("Monthly Revenue Trend")
monthly_sales = df.groupby(df["transaction_date"].dt.to_period("M"))["Revenue"].sum()
monthly_sales.index = monthly_sales.index.astype(str)
st.line_chart(monthly_sales)

st.subheader("Sales Data")
st.dataframe(df, use_container_width=True)
