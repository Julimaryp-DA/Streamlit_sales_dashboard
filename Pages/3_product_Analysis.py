import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from utils.data_loader import load_data

df = load_data() 

# Filters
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

st.title("🛍️ Product Analysis")

product_sales = filtered_df.groupby("Product line")["Total"].sum().sort_values()

st.subheader("Sales by Product Line")
fig, ax = plt.subplots()
product_sales.plot(kind="barh", ax=ax, color="purple")
plt.xticks(rotation=45)
st.pyplot(fig)

st.subheader("Quantity Sold by Product Line")
qty = filtered_df.groupby("Product line")["Quantity"].sum()

fig2, ax2 = plt.subplots()
qty.plot(kind="bar", ax=ax2, color="skyblue")
plt.xticks(rotation=45)
st.pyplot(fig2)

st.subheader("Best Performing Product Line")
st.success(product_sales.idxmax())

st.subheader("Sales Distribution by Product Line")

fig, ax = plt.subplots()
sns.boxplot(data=filtered_df, x="Product line", y="Total", ax=ax)
plt.xticks(rotation=45)
st.pyplot(fig)

st.subheader("📌 Key Insights")

top_city = filtered_df.groupby("City")["Total"].sum().idxmax()
st.write(f"🔹 Top performing city: {top_city}")