import pandas as pd
import os

def transform_data(df):

    print("\n" + "=" * 50)
    print("DATA TRANSFORMATION")
    print("=" * 50)

    df["Date"] = pd.to_datetime(df["Date"])

    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.month
    df["Month_Name"] = df["Date"].dt.month_name()
    df["Quarter"] = df["Date"].dt.quarter
    df["Day_Name"] = df["Date"].dt.day_name()

    df["Calculated_Total"] = (
        df["Quantity"] * df["Price per Unit"]
    )

    os.makedirs("data/processed", exist_ok=True)

    df.to_csv(
        "data/processed/processed_sales.csv",
        index=False
    )

    print("Transformation Complete ✅")
    print("Processed CSV saved!")

    return df