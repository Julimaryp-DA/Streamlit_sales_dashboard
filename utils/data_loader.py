import pandas as pd

def load_data():
    df = pd.read_csv("data/supermarket_sales_dataset.csv")

    # Convert date column
    df["Date"] = pd.to_datetime(df["Date"])

    # Create extra features
    df["Month"] = df["Date"].dt.month
    df["Day"] = df["Date"].dt.day
    df["Year"] = df["Date"].dt.year

    return df