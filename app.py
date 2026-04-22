import streamlit as st

st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("📊 Sales Analysis Dashboard")
st.write("Navigate using the left sidebar pages.")
st.sidebar.title("📌 Navigation")
st.sidebar.info("Choose analysis from pages")

st.markdown("""
This dashboard provides insights into:
- Sales performance
- Product trends
- Customer behavior
- Branch analysis
""")