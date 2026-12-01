
import streamlit as st
import plotly.express as px

from src.ui.data_context import initialize_page
from src.ui.components import render_footer


df = initialize_page("Profitability Analysis")

sales = df["Sales"].sum()
profit = df["Profit"].sum()

margin = profit / sales * 100 if sales else 0

loss_records = int((df["Profit"] < 0).sum())
loss_rate = loss_records / len(df) * 100

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Profit", f"{profit:,.2f}")
col2.metric("Profit Margin", f"{margin:.2f}%")
col3.metric("Loss Transactions", f"{loss_records:,}")
col4.metric("Loss Rate", f"{loss_rate:.2f}%")

st.divider()

category = (
    df.groupby("Category", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
)

category["Profit Margin"] = (
    category["Profit"]
    .div(category["Sales"].where(category["Sales"] != 0))
    .mul(100)
)

left, right = st.columns(2)

with left:
    fig = px.bar(
        category,
        x="Category",
        y="Profit",
        color="Category",
        title="Profit by Category",
        template="plotly_white"
    )

    st.plotly_chart(fig, width="stretch")

with right:
    fig = px.bar(
        category,
        x="Category",
        y="Profit Margin",
        title="Category Profit Margin (%)",
        color="Profit Margin",
        template="plotly_white"
    )

    st.plotly_chart(fig, width="stretch")

st.divider()

st.subheader("Discount Impact on Profit")

sample = df.sample(
    n=min(5000, len(df)),
    random_state=42
)

fig = px.scatter(
    sample,
    x="Discount",
    y="Profit",
    color="Category",
    opacity=0.5,
    title="Discount vs Profit",
    template="plotly_white"
)

st.plotly_chart(fig, width="stretch")

st.caption(
    "Visualization uses a reproducible sample "
    "of up to 5,000 transaction records."
)

st.subheader("Top 15 Loss-Making Products")

products = (
    df.groupby(
        ["Product ID", "Product Name"],
        as_index=False
    )
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
)

loss_products = (
    products[products["Profit"] < 0]
    .nsmallest(15, "Profit")
)

st.dataframe(
    loss_products,
    width="stretch",
    hide_index=True
)

render_footer()
