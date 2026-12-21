
# Name: Anmol Tamboli
# Roll No: RU-25-10227
# Unit: 5
# Question No: 5.1 - Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

# Create sales dataset
data = {
    "Order_ID": list(range(101, 117)),
    "Date": [
        "2026-01-01", "2026-01-02", "2026-01-03", "2026-01-04",
        "2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08",
        "2026-01-09", "2026-01-10", "2026-01-11", "2026-01-12",
        "2026-01-13", "2026-01-14", "2026-01-15", "2026-01-16"
    ],
    "Region": [
        "North", "South", "East", "West",
        "North", "South", "East", "West",
        "North", "South", "East", "West",
        "North", "South", "East", "West"
    ],
    "Category": [
        "Electronics", "Clothing", "Food", "Electronics",
        "Clothing", "Food", "Electronics", "Clothing",
        "Food", "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food", "Electronics"
    ],
    "Product": [
        "Laptop", "Shirt", "Rice", "Phone",
        "Shoes", "Wheat", "Tablet", "Jeans",
        "Oil", "Laptop", "Shirt", "Rice",
        "Phone", "Shoes", "Wheat", "Tablet"
    ],
    "Units_Sold": [
        2, 5, 10, np.nan, 4, 8, 3, 6,
        12, 2, np.nan, 9, 4, 5, 7, 3
    ],
    "Unit_Price": [
        50000, 800, 100, 30000, np.nan, 60, 20000, 1200,
        150, 50000, 800, 100, 30000, 2500, 60, 20000
    ]
}

df = pd.DataFrame(data)

# Add 2 duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Data:")
print(df)

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing numerical values with median
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)
df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Fill missing text values with mode
for column in ["Region", "Category", "Product"]:
    df[column] = df[column].fillna(df[column].mode()[0])

# Calculate total sales using Series arithmetic
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

# Display using loc and iloc
print("\nUsing loc:")
print(df.loc[0:4, ["Product", "Total_Sales"]])

print("\nUsing iloc:")
print(df.iloc[0:5, 0:4])

# Group by Region and Category
summary = df.groupby(["Region", "Category"]).agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Number_of_Orders=("Order_ID", "count")
)

print("\nGrouped Sales Summary:")
print(summary)

# Statistical description
print("\nSales Description:")
print(df["Total_Sales"].describe())

# Save cleaned data
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned data saved in cleaned_sales.csv")
