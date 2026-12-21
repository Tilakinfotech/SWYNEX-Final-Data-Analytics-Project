import pandas as pd

df = pd.read_csv("Amazon_Sales_Cleaned.csv")

print("CLEANED DATASET VERIFICATION")
print("Shape:", df.shape)

print("\nDate Range:")
print("Start:", df["Date"].min())
print("End:", df["Date"].max())

print("\nMissing Values:")
print(df.isnull().sum().sort_values(ascending=False).head(10))

print("\nDuplicate Rows:", df.duplicated().sum())