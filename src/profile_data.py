
from pathlib import Path
import pandas as pd

# Step 1: Find the project folder
BASE_DIR = Path(__file__).resolve().parents[1]

# Step 2: Locate the dataset
file_path = BASE_DIR / "data" / "raw" / "Sample - Superstore.csv"

# Step 3: Read the dataset
df = pd.read_csv(file_path, encoding="cp1252")

# Step 4: Check total rows and columns
print("========== DATASET OVERVIEW ==========")
print("Total Rows:", len(df))
print("Total Columns:", len(df.columns))

# Step 5: Check duplicate records
print("\n========== DUPLICATE CHECK ==========")
print("Duplicate Rows:", df.duplicated().sum())

# Step 6: Check duplicate Row IDs
print("Duplicate Row IDs:", df["Row ID"].duplicated().sum())

# Step 7: Check missing values
print("\n========== MISSING VALUE CHECK ==========")
print(df.isnull().sum())

# Step 8: Check invalid sales
print("\n========== SALES VALIDATION ==========")
print("Zero or Negative Sales:", (df["Sales"] <= 0).sum())

# Step 9: Check invalid quantities
print("\n========== QUANTITY VALIDATION ==========")
print("Zero or Negative Quantities:", (df["Quantity"] <= 0).sum())

# Step 10: Display numerical summary
print("\n========== NUMERICAL SUMMARY ==========")
print(df[["Sales", "Quantity", "Discount", "Profit"]].describe())
