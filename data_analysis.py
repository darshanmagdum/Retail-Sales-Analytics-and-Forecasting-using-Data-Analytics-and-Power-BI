import pandas as pd

# dataset load
data = pd.read_csv("Superstore.csv", encoding="latin1")

# first 5 rows show
print("First 5 rows of dataset:")
print(data.head())

# Data Info
print("\nDataset Info:")
print(data.info())

print("\nStatistical Summary:")
print(data.describe())


# Total Sales
print("\nTotal Sales:")
print(data["Sales"].sum())

# Total Profit
print("\nTotal Profit:")
print(data["Profit"].sum())

# Average Sales
print("\nAverage Sales:")
print(data["Sales"].mean())

# Category wise sales
category_sales = data.groupby("Category")["Sales"].sum()

print("\nCategory Wise Sales:")
print(category_sales)

# Region wise sales
region_sales = data.groupby("Region")["Sales"].sum()

print("\nRegion Wise Sales:")
print(region_sales)

# Top 10 Products by Sales
top_products = data.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)

print("\nTop 10 Products by Sales:")
print(top_products)



# Clean dataset export for Power BI
data.to_csv("clean_superstore.csv", index=False)

print("Clean dataset exported successfully")