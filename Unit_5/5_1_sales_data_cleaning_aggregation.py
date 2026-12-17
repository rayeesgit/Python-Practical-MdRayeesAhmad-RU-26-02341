# Name: Md Rayees Ahmad
# Roll Number: RU-26-02341
# Unit: Unit 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question Number: 5.1 - End-to-End Sales Data Cleaning & Aggregation

from pathlib import Path
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
CLEANED_CSV = BASE_DIR / "cleaned_sales.csv"
SUMMARY_TXT = BASE_DIR / "sales_summary.txt"


def build_raw_dataframe() -> pd.DataFrame:
    data = [
        ("ORD01", "2026-11-01", "North", "Electronics", "Laptop", 2, 55000.0),
        ("ORD02", "2026-11-02", "South", "Accessories", "Mouse", 10, 650.0),
        ("ORD03", "2026-11-03", "East", "Electronics", "Tablet", np.nan, 18000.0),
        ("ORD04", "2026-11-04", "West", "Stationery", "Notebook", 25, 120.0),
        ("ORD05", "2026-11-05", "North", "Accessories", "Keyboard", 5, 2200.0),
        ("ORD06", "2026-11-06", np.nan, "Electronics", "Monitor", 3, 14500.0),
        ("ORD07", "2026-11-07", "South", "Stationery", "Pen Set", 15, np.nan),
        ("ORD08", "2026-11-08", "East", "Accessories", "USB-C Hub", 6, 1300.0),
        ("ORD09", "2026-11-09", "West", "Electronics", "Headphones", 4, 3200.0),
        ("ORD10", "2026-11-10", "North", "Stationery", "Planner", 12, 350.0),
        ("ORD11", "2026-11-11", "South", "Electronics", "Laptop", 1, 56000.0),
        ("ORD12", "2026-11-12", "East", "Stationery", "Marker Box", 8, 250.0),
        ("ORD13", "2026-11-13", "West", "Accessories", "Webcam", 3, 2800.0),
        ("ORD14", "2026-11-14", "North", "Electronics", "Tablet", 2, 17500.0),
        ("ORD15", "2026-11-15", "South", "Accessories", "Laptop Stand", 7, 900.0),
        ("ORD16", "2026-11-16", "East", "Electronics", "Monitor", 2, 14200.0),
        # 2 intentional duplicate rows
        ("ORD02", "2026-11-02", "South", "Accessories", "Mouse", 10, 650.0),
        ("ORD09", "2026-11-09", "West", "Electronics", "Headphones", 4, 3200.0),
    ]
    return pd.DataFrame(
        data,
        columns=["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"],
    )


def main() -> None:
    df = build_raw_dataframe()
    raw_shape = df.shape
    raw_nulls = df.isna().sum().to_dict()

    # Remove duplicates
    df = df.drop_duplicates().copy()

    # Impute missing values using median (numeric) and mode (categorical)
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])

    # Series arithmetic & data alignment
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    # Filtering with loc and iloc
    high_value = df.loc[df["Total_Sales"] >= 20000, ["Order_ID", "Region", "Product", "Total_Sales"]]
    first_five = df.iloc[:5, [0, 2, 4, 7]]

    # Grouped summaries
    region_summary = df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2)
    category_summary = df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2)
    desc = df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2)

    df.to_csv(CLEANED_CSV, index=False)

    report = "\n".join([
        "=" * 68,
        "           SALES DATA CLEANING & AGGREGATION SUMMARY",
        "=" * 68,
        f"Raw Shape       : {raw_shape}",
        f"Cleaned Shape   : {df.shape}",
        f"Raw Null Counts : {raw_nulls}",
        "-" * 68,
        "High-Value Orders (loc filter >= Rs. 20,000):",
        high_value.to_string(index=False),
        "-" * 68,
        "Sample First 5 Rows (iloc):",
        first_five.to_string(index=False),
        "-" * 68,
        "Sales by Region (groupby + agg):",
        region_summary.to_string(),
        "-" * 68,
        "Sales by Category (groupby + agg):",
        category_summary.to_string(),
        "-" * 68,
        "Descriptive Statistics (describe):",
        desc.to_string(),
        "=" * 68,
    ])
    SUMMARY_TXT.write_text(report + "\n", encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
