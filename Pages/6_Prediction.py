import streamlit as st 
from sklearn.linear_model import LinearRegression
from utils.data_loader import load_data

df = load_data()

features = df[["Unit price", "Quantity"]]
target = df["Total"]

model = LinearRegression()
model.fit(features, target)

# Prediction input
unit_price = st.number_input("Unit Price")
quantity = st.number_input("Quantity")

if st.button("Predict"):
    pred = model.predict([[unit_price, quantity]])
    st.success(f"Predicted Total: {pred[0]:.2f}")