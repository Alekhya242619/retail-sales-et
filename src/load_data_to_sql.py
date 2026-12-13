
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

# STEP 1: Find project folder
BASE_DIR = Path(__file__).resolve().parents[1]

# STEP 2: Locate processed CSV
file_path = BASE_DIR / "data" / "processed" / "retail_sales_cleaned.csv"

# STEP 3: Read cleaned data
df = pd.read_csv(file_path, encoding="cp1252", encoding_errors="replace")

# STEP 4: Fix the SQL column name
df = df.rename(columns={"sub-category": "sub_category"})

# STEP 5: Define SQL Server connection
server = "LAPTOP-S6K0KVJL"
database = "RetailSalesDB"
driver = "ODBC Driver 18 for SQL Server"

connection_string = (
    f"DRIVER={{{driver}}};"
    f"SERVER={server};"
    f"DATABASE={database};"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

# STEP 6: Create SQLAlchemy engine
connection_url = (
    "mssql+pyodbc:///?odbc_connect="
    + quote_plus(connection_string)
)

engine = create_engine(connection_url)

# STEP 7: Load data into SQL Server
try:
    with engine.begin() as connection:
        df.to_sql(
            name="retail_sales",
            con=connection,
            schema="dbo",
            if_exists="append",
            index=False,
            chunksize=1000

        )

    print("Data loaded successfully!")
    print("Total rows loaded:", len(df))

except Exception as error:
    print("Data loading failed!")
    print(error)

finally:
    engine.dispose()
