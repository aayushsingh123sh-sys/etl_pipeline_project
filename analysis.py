import sqlite3
import pandas as pd

# 1. Connect to the database
conn = sqlite3.connect('sales_data.db')

print("--- QUERY 1: TOTAL REVENUE ---")
# SQL Logic: SUM adds up all the numbers in the 'purchase_amount' column
query1 = "SELECT SUM(purchase_amount) as total_revenue FROM transactions"
df1 = pd.read_sql(query1, conn)
print(df1)
print("\n") # Just adding a blank line for readability

print("--- QUERY 2: AVERAGE ORDER VALUE ---")
# SQL Logic: AVG calculates the mean
query2 = "SELECT AVG(purchase_amount) as avg_order_value FROM transactions"
df2 = pd.read_sql(query2, conn)
print(df2)
print("\n")

print("--- QUERY 3: TOP CUSTOMERS ---")
# SQL Logic: 
# 1. GROUP BY full_name -> Groups all purchases by each person
# 2. SUM(purchase_amount) -> Adds their total spend
# 3. ORDER BY total_spend DESC -> Puts the highest spender at the top
query3 = """
SELECT full_name, SUM(purchase_amount) as total_spend 
FROM transactions 
GROUP BY full_name 
ORDER BY total_spend DESC
"""
df3 = pd.read_sql(query3, conn)
print(df3)

# Close the connection
conn.close()