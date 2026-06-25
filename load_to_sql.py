import pandas as pd
import sqlite3

df = pd.read_csv("clean_superstore.csv")

conn = sqlite3.connect("sales_data.db")

df.to_sql(
    "sales",
    conn,
    if_exists="replace",
    index=False
)

print("Data loaded into SQL successfully!")

conn.close()