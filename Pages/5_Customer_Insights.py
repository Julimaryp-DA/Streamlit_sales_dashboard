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

st.title("👥 Customer Insights")

st.subheader("Customer Type Distribution")
fig, ax = plt.subplots()
filtered_df["Customer type"].value_counts().plot(kind="pie", autopct="%1.1f%%", ax=ax)
ax.set_ylabel("")
plt.xticks(rotation=45)
st.pyplot(fig)

st.subheader("Gender Distribution")
fig2, ax2 = plt.subplots()
filtered_df["Gender"].value_counts().plot(kind="bar", ax=ax2)
plt.xticks(rotation=45)
st.pyplot(fig2)

st.subheader("Payment Preference by Customer Type")
pivot = pd.crosstab(filtered_df["Customer type"], filtered_df["Payment"])
st.write(pivot)

st.subheader("Spending by Gender")

fig, ax = plt.subplots()
sns.boxplot(data=filtered_df, x="Gender", y="Total", ax=ax)
plt.xticks(rotation=45)
st.pyplot(fig)

st.subheader("📌 Key Insights")

top_city = filtered_df.groupby("City")["Total"].sum().idxmax()
st.write(f"🔹 Top performing city: {top_city}")