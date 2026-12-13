
from pathlib import Path
import pandas as pd

# STEP 1: Find the project folder
BASE_DIR = Path(__file__).resolve().parents[1]

# STEP 2: Define input and output file paths
input_file = BASE_DIR / "data" / "raw" / "Sample - Superstore.csv"

output_file = BASE_DIR / "data" / "processed" / "retail_sales_cleaned.csv"

# STEP 3: Read the raw CSV file
df = pd.read_csv(input_file, encoding="cp1252")

print("Raw dataset loaded successfully!")
print("Original shape:", df.shape)

# STEP 4: Standardize column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# STEP 5: Convert date columns into datetime
df["order_date"] = pd.to_datetime(
    df["order_date"],
    format="%m/%d/%Y",
    errors="raise"
)

df["ship_date"] = pd.to_datetime(
    df["ship_date"],
    format="%m/%d/%Y",
    errors="raise"
)

# STEP 6: Create order month column
df["order_month"] = df["order_date"].dt.to_period("M").astype(str)

# STEP 7: Calculate profit margin
df["profit_margin"] = (df["profit"] / df["sales"]) * 100

# STEP 8: Create processed folder if it doesn't exist
output_file.parent.mkdir(parents=True, exist_ok=True)

# STEP 9: Save transformed dataset
df.to_csv(output_file, index=False)

# STEP 10: Display transformation results
print("\nTransformation completed successfully!")

print("\nTransformed dataset shape:", df.shape)

print("\nUpdated column names:")
print(df.columns.tolist())

print("\nSample transformed records:")
print(df[[
    "order_date",
    "ship_date",
    "sales",
    "profit",
    "order_month",
    "profit_margin"
]].head())

print("\nOutput file saved at:")
print(output_file)
