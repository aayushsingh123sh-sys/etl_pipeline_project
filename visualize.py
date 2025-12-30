import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# 1. Connect to database
conn = sqlite3.connect('sales_data.db')

# 2. Query the data (Top Customers)
sql_query = """
SELECT full_name, SUM(purchase_amount) as total_spend 
FROM transactions 
GROUP BY full_name 
ORDER BY total_spend DESC
"""
df = pd.read_sql(sql_query, conn)

# 3. Create a Bar Chart
plt.figure(figsize=(10, 6)) # Set size of the chart
plt.bar(df['full_name'], df['total_spend'], color='skyblue')

# 4. Add labels to make it professional
plt.xlabel('Customer Name')
plt.ylabel('Total Spent ($)')
plt.title('Sales by Customer')
plt.xticks(rotation=45) # Rotate names so they don't overlap

# 5. Save the chart as an image
plt.tight_layout()
plt.savefig('sales_chart.png')
print("Chart saved successfully as 'sales_chart.png'!")