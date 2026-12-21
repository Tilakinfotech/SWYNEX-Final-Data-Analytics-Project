import pandas as pd

df = pd.read_csv("Amazon_Sales_Cleaned.csv")

# Convert data types
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

print("========== AMAZON SALES ANALYSIS ==========")

# Overall KPIs
print("\n1. BUSINESS KPIs")
print("Total Sales: ₹", round(df["Amount"].sum(), 2))
print("Total Orders:", df["Order ID"].nunique())
print("Total Quantity:", df["Qty"].sum())
print("Average Order Value: ₹", round(df["Amount"].sum() / df["Order ID"].nunique(), 2))

# Category analysis
print("\n2. CATEGORY-WISE SALES")
print(df.groupby("Category")["Amount"].sum().sort_values(ascending=False).head(10))

# Monthly sales
print("\n3. MONTHLY SALES")
print(df.groupby(df["Date"].dt.to_period("M"))["Amount"].sum())

# Order status
print("\n4. ORDER STATUS")
print(df["Status"].value_counts().head(10))

# Top 10 states
print("\n5. TOP 10 STATES")
print(df.groupby("ship-state")["Amount"].sum().sort_values(ascending=False).head(10))

# Top 10 products
print("\n6. TOP 10 PRODUCTS")
print(df.groupby("SKU")["Amount"].sum().sort_values(ascending=False).head(10))
