import pandas as pd

df = pd.read_csv("Amazon Sale Report.csv", low_memory=False)

print("DUPLICATE ROWS:")
print(df.duplicated().sum())

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nUNNAMED COLUMN:")
print(df["Unnamed: 22"].value_counts(dropna=False).head())

print("\nDATA TYPES:")
print(df.dtypes)