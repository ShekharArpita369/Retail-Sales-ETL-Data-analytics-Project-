import sqlite3
import pandas as pd

# Connect to the database
conn = sqlite3.connect("database/sales.db")

# Read first 5 rows
query = """
SELECT *
FROM retail_sales
LIMIT 5;
"""

df = pd.read_sql(query, conn)

print(df)

conn.close()