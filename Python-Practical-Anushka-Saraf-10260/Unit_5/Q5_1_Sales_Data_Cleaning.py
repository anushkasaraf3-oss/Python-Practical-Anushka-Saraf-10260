# Name: Anushka Saraf
# Roll Number: 10260
# Unit: 5
# Question Number: 5.1
# End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_FILE = BASE_DIR / "cleaned_sales.csv"

def main():
    data = [
        [1001, "2026-11-01", "North", "Electronics", "Mouse", 3, 500],
        [1002, "2026-11-02", "South", "Stationery", "Notebook", 10, 50],
        [1003, "2026-11-03", "East", "Electronics", "Keyboard", 2, 1200],
        [1004, "2026-11-04", "West", "Furniture", "Chair", 1, 3500],
        [1005, "2026-11-05", "North", "Stationery", "Pen", 20, 15],
        [1006, "2026-11-06", "South", "Electronics", "Headphones", 2, 1800],
        [1007, "2026-11-07", "East", "Furniture", "Desk", 1, 6000],
        [1008, "2026-11-08", "West", "Stationery", "Folder", 8, 40],
        [1009, "2026-11-09", "North", "Electronics", "Webcam", 2, 1500],
        [1010, "2026-11-10", "South", "Furniture", "Lamp", 3, 700],
        [1011, "2026-11-11", "East", "Stationery", "Marker", 5, 60],
        [1012, "2026-11-12", "West", "Electronics", "Speaker", 2, 2200],
        [1013, "2026-11-13", "North", "Furniture", "Shelf", 1, 2800],
        [1014, "2026-11-14", "South", "Stationery", "Diary", 4, 150],
        [1015, "2026-11-15", "East", "Electronics", "USB Drive", 6, 450],
    ]
    columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    df = pd.DataFrame(data, columns=columns)

    # Add intentional missing values and two duplicate rows as required.
    df.loc[2, "Units_Sold"] = float("nan")
    df.loc[5, "Unit_Price"] = float("nan")
    df = pd.concat([df, df.iloc[[0, 3]]], ignore_index=True)

    print("===== ORIGINAL DATA =====")
    print(df.to_string(index=False))
    df = df.drop_duplicates().copy()

    # Fill numeric missing values with median and text missing values with mode.
    for column in df.select_dtypes(include="number").columns:
        df[column] = df[column].fillna(df[column].median())
    for column in df.select_dtypes(include="object").columns:
        if df[column].isna().any():
            df[column] = df[column].fillna(df[column].mode().iloc[0])

    # Series arithmetic creates Total_Sales; aligned indexes are retained.
    units = df["Units_Sold"]
    price = df["Unit_Price"]
    df["Total_Sales"] = units * price

    print("\n===== CLEANED DATA =====")
    print(df.to_string(index=False))
    print("\nRows selected with loc (North region):")
    print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
    print("\nRows selected with iloc (first five):")
    print(df.iloc[:5])

    print("\n===== SUMMARY BY REGION =====")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\n===== SUMMARY BY CATEGORY =====")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\n===== DESCRIPTIVE STATISTICS =====")
    print(df.describe())
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"\nCleaned data saved to {OUTPUT_FILE.name}")

if __name__ == "__main__":
    main()
