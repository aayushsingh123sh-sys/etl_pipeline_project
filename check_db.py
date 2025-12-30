import sqlite3
import pandas as pd

# Connect to the database we just created
conn = sqlite3.connect('sales_data.db')

# Run a SQL query to see the clean data
df = pd.read_sql("SELECT * FROM transactions", conn)
print(df)