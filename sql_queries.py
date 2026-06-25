import sqlite3
import pandas as pd

conn = sqlite3.connect(
    r"C:\Users\User\Downloads\Sample - Superstore.csv\sales_data.db"
)

query = """
SELECT
Category,
ROUND(SUM(Sales),2) AS Total_Sales,
ROUND(SUM(Profit),2) AS Total_Profit
FROM sales
GROUP BY Category
ORDER BY Total_Sales DESC
"""

result = pd.read_sql(query, conn)

print(result)

conn.close()