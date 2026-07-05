import streamlit as st
import csv

products = []
sales = []
profits = []

with open("sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        products.append(row["product"])
        sales.append(int(row["sales"]))
        profits.append(int(row["profit"]))

st.title("AI-Assisted Data Science Dashboard")

st.subheader("Sales Dataset")

for i in range(len(products)):
    st.write(products[i], sales[i], profits[i])

st.subheader("AI Insights")

highest_sales = max(sales)
index = sales.index(highest_sales)

st.write("Top selling product:", products[index])
st.write("Highest sales:", highest_sales)

total_profit = sum(profits)

st.write("Total Profit:", total_profit)

question = st.text_input("Ask AI about data")

if question:

    q = question.lower()

    if "highest sales" in q:
        st.success(
            f"{products[index]} has highest sales of {highest_sales}"
        )

    elif "total profit" in q:
        st.success(
            f"Total profit is {total_profit}"
        )

    else:
        st.warning("Question not recognized")