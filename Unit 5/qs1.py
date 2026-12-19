


import pandas as pd
import numpy as np

# Create sales dataset

data = {
    "Order_ID": range(1, 16),
    "Date": [
        "2026-01-01", "2026-01-02", "2026-01-03",
        "2026-01-04", "2026-01-05", "2026-01-06",
        "2026-01-07", "2026-01-08", "2026-01-09",
        "2026-01-10", "2026-01-11", "2026-01-12",
        "2026-01-13", "2026-01-14", "2026-01-15"
    ],
    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East"
    ],
    "Category": [
        "Electronics", "Grocery", "Clothing", "Electronics",
        "Grocery", "Clothing", "Electronics", "Grocery",
        "Clothing", "Electronics", "Grocery", "Clothing",
        "Electronics", "Grocery", "Clothing"
    ],
    "Product": [
        "Laptop", "Rice", "Shirt", "Phone", "Oil",
        "Jeans", "Mouse", "Wheat", "Shoes", "Tablet",
        "Sugar", "Jacket", "Keyboard", "Tea", "Watch"
    ],
    "Units_Sold": [
        2, 5, np.nan, 3, 8, 4, 6, 10, 3, 2,
        7, 5, 4, 6, 3
    ],
    "Unit_Price": [
        50000, 60, 800, 30000, np.nan, 1200,
        500, 45, 1500, 25000, 50, 2000,
        700, 400, 3000
    ]
}

df = pd.DataFrame(data)

# Add two duplicate rows

df = pd.concat(
    [df, df.iloc[[0, 1]]],
    ignore_index=True
)

print("Original Data:")
print(df)

# Remove duplicate records

df = df.drop_duplicates()

# Handle missing values

df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Series arithmetic and alignment

units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units * price

print("\nCleaned Data:")
print(df)

# Indexing using loc

print("\nUsing LOC:")
print(df.loc[df["Region"] == "North"])

# Indexing using iloc

print("\nUsing ILOC:")
print(df.iloc[0:5])

# Group by Region

print("\nRegion-wise Summary:")
print(
    df.groupby("Region")["Total_Sales"].agg(
        ["sum", "mean", "count"]
    )
)

# Group by Category

print("\nCategory-wise Summary:")
print(
    df.groupby("Category")["Total_Sales"].agg(
        ["sum", "mean", "count"]
    )
)

# Statistical description

print("\nStatistical Description:")
print(df.describe())

print("\nData Cleaning Completed.")
