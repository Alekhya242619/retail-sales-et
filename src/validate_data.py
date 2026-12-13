
from pathlib import Path
import pandas as pd

# STEP 1: Find project folder
BASE_DIR = Path(__file__).resolve().parents[1]

# STEP 2: Locate processed dataset
file_path = BASE_DIR / "data" / "processed" / "retail_sales_cleaned.csv"

# STEP 3: Read processed dataset
df = pd.read_csv(file_path)

print("========== VALIDATION REPORT ==========")

# STEP 4: Check row count
print("\nTotal Rows:", len(df))

# STEP 5: Check column count
print("Total Columns:", len(df.columns))

# STEP 6: Check duplicate records
print("Duplicate Rows:", df.duplicated().sum())

# STEP 7: Check missing values
print("Total Missing Values:", df.isnull().sum().sum())

# STEP 8: Check date columns
print("\nOrder Date Data Type:", df["order_date"].dtype)
print("Ship Date Data Type:", df["ship_date"].dtype)

# STEP 9: Check newly created columns
print("\nOrder Month Column Exists:", "order_month" in df.columns)
print("Profit Margin Column Exists:", "profit_margin" in df.columns)

# STEP 10: Check sales and profit margin
print("\nTotal Sales:", round(df["sales"].sum(), 2))
print("Total Profit:", round(df["profit"].sum(), 2))

print("\n========== VALIDATION COMPLETED ==========")
