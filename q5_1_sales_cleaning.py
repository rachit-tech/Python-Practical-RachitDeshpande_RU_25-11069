# Name: Rachit | Roll No: <YourRollNo> | Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation
import numpy as np
import pandas as pd

rows = [
    (1001, "2026-01-05", "North", "Electronics", "Laptop", 3, 55000),
    (1002, "2026-01-07", "South", "Electronics", "Phone", 5, 20000),
    (1003, "2026-01-09", "East", "Furniture", "Chair", 10, 3500),
    (1004, "2026-01-12", "West", "Furniture", "Desk", 4, 8000),
    (1005, "2026-01-15", "North", "Stationery", "Notebook", 100, 60),
    (1006, "2026-01-18", "South", "Stationery", "Pen", 200, 15),
    (1007, "2026-01-21", "East", "Electronics", "Tablet", 6, 30000),
    (1008, "2026-01-25", "West", "Electronics", "Monitor", 7, 12000),
    (1009, "2026-02-02", "North", "Furniture", "Shelf", 5, 4500),
    (1010, "2026-02-06", "South", "Furniture", "Sofa", 2, 25000),
    (1011, "2026-02-10", "East", "Stationery", "Stapler", 50, 120),
    (1012, "2026-02-14", "West", "Electronics", "Keyboard", 15, 1500),
    (1013, "2026-02-18", "North", "Electronics", "Mouse", 25, 700),
    (1014, "2026-02-22", "South", "Stationery", "Folder", 80, 40),
    (1015, "2026-02-27", "East", "Furniture", "Table", 3, 9000),
]
df = pd.DataFrame(rows, columns=["Order_ID", "Date", "Region", "Category", "Product",
                                 "Units_Sold", "Unit_Price"])
df = pd.concat([df, df.iloc[[2, 7]]], ignore_index=True)       # 2 duplicate rows
df["Date"] = pd.to_datetime(df["Date"])
df.loc[3, "Units_Sold"] = np.nan                               # intentional NaNs
df.loc[6, "Unit_Price"] = np.nan
df.loc[9, "Region"] = np.nan
df.loc[11, "Category"] = np.nan
print("RAW DATA (with NaN & duplicates):", df.shape)
print(df.isna().sum().to_string(), "\n")

df = df.drop_duplicates().reset_index(drop=True)
print("After removing duplicates:", df.shape)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
print("Missing values after cleaning:", int(df.isna().sum().sum()), "\n")

df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]        # Series arithmetic (index-aligned)

print("loc  - North region, selected columns:")
print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]], "\n")
print("iloc - first 3 rows, first 4 columns:")
print(df.iloc[:3, :4], "\n")
print("High-value orders (Total_Sales > 100000):")
print(df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Product", "Total_Sales"]], "\n")

print("Summary by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")
print("Summary by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")
print("describe():")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
