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

st.title("📈 Trend Analysis")

monthly_sales = filtered_df.groupby("Month")["Total"].sum()

st.subheader("Monthly Sales Trend")

fig, ax = plt.subplots()
monthly_sales.plot(marker="o", ax=ax)
plt.xticks(rotation=45)
st.pyplot(fig)

st.subheader("Sales vs Rating Correlation")

fig2, ax2 = plt.subplots()
sns.scatterplot(data=filtered_df, x="Rating", y="Total", ax=ax2)
plt.xticks(rotation=45)
st.pyplot(fig2)

st.subheader("Heatmap of Correlation")

fig3, ax3 = plt.subplots()
sns.heatmap(df[["Unit price","Quantity","Total","Rating"]].corr(), annot=True, ax=ax3)
plt.xticks(rotation=45)
st.pyplot(fig3)
