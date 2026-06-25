import pandas as pd

df = pd.read_csv(
    r"C:\Users\User\Downloads\Sample - Superstore.csv\Sample - Superstore.csv",
    encoding="latin1"
)

# Convert dates
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

# Create useful columns
df['Month'] = df['Order Date'].dt.month
df['Year'] = df['Order Date'].dt.year
df['Profit Margin'] = (df['Profit'] / df['Sales']) * 100

# Save cleaned dataset
df.to_csv(
    r"C:\Users\User\Downloads\Sample - Superstore.csv\clean_superstore.csv",
    index=False
)

print("Clean dataset saved successfully!")
print(df.shape)