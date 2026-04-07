# python -m streamlit run app.py

import streamlit as st
import pandas as pd

st.title("Retail Sales Analytics Dashboard")

data = pd.read_csv("Superstore.csv", encoding="latin1")

st.subheader("Dataset Preview")
st.dataframe(data.head(10))

st.subheader("Key Metrics")
st.write("Total Sales:", data["Sales"].sum())
st.write("Total Profit:", data["Profit"].sum())

st.subheader("Category Wise Sales")
category_sales = data.groupby("Category")["Sales"].sum()
st.bar_chart(category_sales)

st.subheader("Region Wise Sales")
region_sales = data.groupby("Region")["Sales"].sum()
st.bar_chart(region_sales)

category = st.selectbox("Select Category", data["Category"].unique())

filtered_data = data[data["Category"] == category]

st.write("Filtered Data")
st.dataframe(filtered_data.head()) 

# User ko UI me data change karna ho to
# edited_data = st.data_editor(data)