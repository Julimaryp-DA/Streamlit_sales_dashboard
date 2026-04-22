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

st.title("🏢 Branch Analysis")

branch_sales = filtered_df.groupby("Branch")["Total"].sum()

st.subheader("Total Sales by Branch")
fig, ax = plt.subplots()
branch_sales.plot(kind="bar", color="orange", ax=ax)
plt.xticks(rotation=45)
st.pyplot(fig)

st.subheader("Average Rating by Branch")
rating = filtered_df.groupby("Branch")["Rating"].mean()

fig2, ax2 = plt.subplots()
rating.plot(kind="bar", color="green", ax=ax2)
plt.xticks(rotation=45)
st.pyplot(fig2)

st.subheader("Branch-wise Transaction Count")
st.write(df["Branch"].value_counts())

st.subheader("Branch Sales Distribution")

fig, ax = plt.subplots()
sns.boxplot(data=filtered_df, x="Branch", y="Total", ax=ax)
plt.xticks(rotation=45)
st.pyplot(fig)

st.subheader("📌 Key Insights")

top_city = filtered_df.groupby("City")["Total"].sum().idxmax()
st.write(f"🔹 Top performing city: {top_city}")