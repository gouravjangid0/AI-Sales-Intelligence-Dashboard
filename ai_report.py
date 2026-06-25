import sqlite3
import pandas as pd
import os

print("Current Folder:", os.getcwd())

# CONNECT TO DATABASE
conn = sqlite3.connect(
    r"D:\project_AI_Sales_Intelligence_Dashboard\sales_data.db"
)

# CHECK AVAILABLE TABLES
tables = pd.read_sql(
    "SELECT name FROM sqlite_master WHERE type='table';",
    conn
)

print("\nAvailable Tables:")
print(tables)

# STOP IF SALES TABLE DOESN'T EXIST
if "sales" not in tables["name"].values:
    print("\nERROR: 'sales' table not found!")
    conn.close()
    exit()

# TOTAL SALES
sales = pd.read_sql("""
SELECT ROUND(SUM(Sales),2) AS Total_Sales
FROM sales
""", conn)

# TOTAL PROFIT
profit = pd.read_sql("""
SELECT ROUND(SUM(Profit),2) AS Total_Profit
FROM sales
""", conn)

# BEST REGION
region = pd.read_sql("""
SELECT Region,
ROUND(SUM(Sales),2) AS Total_Sales
FROM sales
GROUP BY Region
ORDER BY Total_Sales DESC
LIMIT 1
""", conn)

# BEST CATEGORY
category = pd.read_sql("""
SELECT Category,
ROUND(SUM(Profit),2) AS Total_Profit
FROM sales
GROUP BY Category
ORDER BY Total_Profit DESC
LIMIT 1
""", conn)

print("\n===================================")
print("      AI BUSINESS REPORT")
print("===================================\n")

print(f"Total Sales  : ${sales.iloc[0,0]:,.2f}")
print(f"Total Profit : ${profit.iloc[0,0]:,.2f}")

print("\nKEY INSIGHTS")
print("-" * 40)

print(
    f"1. {region.iloc[0,0]} region generated the highest sales "
    f"(${region.iloc[0,1]:,.2f})."
)

print(
    f"2. {category.iloc[0,0]} is the most profitable category "
    f"(${category.iloc[0,1]:,.2f})."
)

print("\nRECOMMENDATIONS")
print("-" * 40)

print("• Increase marketing budget in top-performing regions.")
print("• Focus inventory on high-profit categories.")
print("• Review discount strategy for low-profit products.")
print("• Monitor loss-making products and optimize pricing.")

conn.close()