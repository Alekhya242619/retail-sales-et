
import pyodbc

# Step 1: Define SQL Server connection details
server = "LAPTOP-S6K0KVJL"
database = "RetailSalesDB"
driver = "{ODBC Driver 18 for SQL Server}"

# Step 2: Create connection string
connection_string = (
    f"DRIVER={driver};"
    f"SERVER={server};"
    f"DATABASE={database};"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

# Step 3: Connect to SQL Server
try:
    connection = pyodbc.connect(connection_string)

    print("Successfully connected to SQL Server!")

    # Step 4: Create a cursor
    cursor = connection.cursor()

    # Step 5: Check current database
    cursor.execute("SELECT DB_NAME()")

    result = cursor.fetchone()

    print("Connected Database:", result[0])

    # Step 6: Close connection
    cursor.close()
    connection.close()

    print("SQL Server connection closed successfully!")

except pyodbc.Error as error:
    print("SQL Server connection failed!")
    print(error)
