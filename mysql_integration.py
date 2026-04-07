import pandas as pd
import mysql.connector

# dataset load
data = pd.read_csv("clean_superstore.csv")

# MySQL connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="mysql123",   # yaha apna mysql password
    database="retail_sales"
)

cursor = conn.cursor()

for index, row in data.iterrows():
    cursor.execute(
        "INSERT INTO sales_data (category,sales,profit,quantity,region) VALUES (%s,%s,%s,%s,%s)",
        (row["Category"], row["Sales"], row["Profit"], row["Quantity"], row["Region"])
    )

conn.commit()

print("Data inserted successfully")