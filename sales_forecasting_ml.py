import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import numpy as np

data = pd.read_csv("Superstore.csv", encoding="latin1")

data["Order Date"] = pd.to_datetime(data["Order Date"])
data["Month"] = data["Order Date"].dt.month

month_sales = data.groupby("Month")["Sales"].sum().reset_index()

X = month_sales[["Month"]]
y = month_sales["Sales"]

model = LinearRegression()
model.fit(X, y)

future_months = np.array([[13],[14],[15]])

predicted_sales = model.predict(future_months)

print("Predicted Sales:", predicted_sales)

plt.plot(month_sales["Month"], month_sales["Sales"], marker="o", label="Actual")
plt.plot(future_months, predicted_sales, marker="o", linestyle="dashed", label="Predicted")

plt.title("Sales Forecast")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.legend()
plt.show()