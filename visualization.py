import pandas as pd
import matplotlib.pyplot as plt

# dataset load
data = pd.read_csv("Superstore.csv", encoding="latin1")

# Now we working for graphs.

# Category wise sales graph
category_sales = data.groupby("Category")["Sales"].sum()

plt.figure()
category_sales.plot(kind="bar")

plt.title("Category Wise Sales")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.show()

# Rgion wise Sales graph
region_sales = data.groupby("Region")["Sales"].sum()

plt.figure()
region_sales.plot(kind="bar")

plt.title("Region Wise Sales")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.show()


# Order Date ko datetime format me convert karna
data["Order Date"] = pd.to_datetime(data["Order Date"])

# Month column create karna
data["Month"] = data["Order Date"].dt.month

month_sales = data.groupby("Month")["Sales"].sum()

# Line Graph will Create

import matplotlib.pyplot as plt

plt.figure()

month_sales.plot(kind="line", marker="o")

plt.title("Month-wise Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.show()

# Top 10 products by sales
top_products = data.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)

plt.figure()

top_products.plot(kind="bar")

plt.title("Top 10 Products by Sales")
plt.xlabel("Product Name")
plt.ylabel("Total Sales")

plt.xticks(rotation=90)

plt.show()

# Profit vs Sales scatter plot
plt.figure()

plt.scatter(data["Sales"], data["Profit"])

plt.title("Profit vs Sales")
plt.xlabel("Sales")
plt.ylabel("Profit")

plt.show()



data.to_csv("clean_retail_sales.csv", index=False)
