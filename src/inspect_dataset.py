
from pathlib import Path
import pandas as pd

# Step 1: Find the project folder
BASE_DIR = Path(__file__).resolve().parents[1]

# Step 2: Specify the CSV file location
file_path = BASE_DIR / "data" / "raw" / "Sample - Superstore.csv"

# Step 3: Check whether the file exists
if not file_path.exists():
    raise FileNotFoundError(f"Dataset not found: {file_path}")

# Step 4: Read the CSV file
df = pd.read_csv(file_path, encoding="cp1252")

# Step 5: Display dataset information
print("Dataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Information:")
df.info()
