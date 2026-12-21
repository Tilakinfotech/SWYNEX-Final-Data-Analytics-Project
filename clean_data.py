import pandas as pd

# Load original dataset
df = pd.read_csv("Amazon Sale Report.csv", low_memory=False)

# Remove unwanted column
df.drop(columns=["Unnamed: 22"], inplace=True)

# Remove unnecessary index column
df.drop(columns=["index"], inplace=True)

# Convert Date column
df["Date"] = pd.to_datetime(
    df["Date"],
    format="%m-%d-%y",
    errors="coerce"
)

# Clean column names
df.columns = df.columns.str.strip()

# Save cleaned dataset
df.to_csv("Amazon_Sales_Cleaned.csv", index=False)

print("Data Cleaning Completed!")
print("Rows and Columns:", df.shape)
print("Missing Values:", df.isnull().sum().sum())
print("Cleaned file saved successfully!")