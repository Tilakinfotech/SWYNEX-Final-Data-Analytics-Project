import pandas as pd

file_path = "Amazon Sale Report.csv"

df = pd.read_csv(file_path)

print("Dataset loaded successfully!")
print("Rows and Columns:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())