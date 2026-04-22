import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from utils.data_loader import load_data

# Filters

df = load_data()
city = st.selectbox("Select City", df["City"].unique())
branch = st.selectbox("Select Branch", df["Branch"].unique())

filtered_df = df[(df["City"] == city) & (df["Branch"] == branch)]

date_range = st.date_input("Select Date Range", [])

if len(date_range) == 2:
    start, end = date_range
    filtered_df = filtered_df[
        (filtered_df["Date"] >= str(start)) &
        (filtered_df["Date"] <= str(end))
    ]

st.title("📊 Overview Dashboard")

# KPIs
total_sales = filtered_df["Total"].sum()
total_orders = filtered_df["Invoice ID"].nunique()
avg_rating = filtered_df["Rating"].mean()

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"{total_sales:,.2f}")
col2.metric("Total Orders", total_orders)
col3.metric("Avg Rating", round(avg_rating, 2))

st.divider()

# Sales by City
st.subheader("Sales by City")
city_sales = filtered_df.groupby("City")["Total"].sum()

fig, ax = plt.subplots()
city_sales.plot(kind="bar", ax=ax)
plt.xticks(rotation=45)
st.pyplot(fig)

# Payment methods
st.subheader("Payment Methods Distribution")
fig2, ax2 = plt.subplots()
filtered_df["Payment"].value_counts().plot(kind="pie", autopct="%1.1f%%", ax=ax2)
ax2.set_ylabel("")
plt.xticks(rotation=45)
st.pyplot(fig2)

csv = filtered_df.to_csv(index=False).encode('utf-8')

st.download_button(
    "Download Data",
    csv,
    "report.csv",
    "text/csv"
)
