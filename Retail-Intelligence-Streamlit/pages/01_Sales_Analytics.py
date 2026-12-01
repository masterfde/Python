
import streamlit as st
import plotly.express as px

from src.ui.data_context import initialize_page
from src.ui.components import render_footer


df = initialize_page("Sales Analytics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"{df['Sales'].sum():,.2f}")
col2.metric("Total Orders", f"{df['Order ID'].nunique():,}")
col3.metric("Quantity Sold", f"{df['Quantity'].sum():,}")

st.divider()

left, right = st.columns(2)

with left:
    category = (
        df.groupby("Category", as_index=False)
        ["Sales"].sum()
    )

    fig = px.bar(
        category,
        x="Category",
        y="Sales",
        color="Category",
        title="Sales by Category",
        template="plotly_white"
    )

    st.plotly_chart(fig, width="stretch")

with right:
    subcategory = (
        df.groupby("Sub-Category", as_index=False)
        ["Sales"].sum()
        .sort_values("Sales")
    )

    fig = px.bar(
        subcategory,
        x="Sales",
        y="Sub-Category",
        orientation="h",
        title="Sales by Subcategory",
        template="plotly_white"
    )

    st.plotly_chart(fig, width="stretch")

st.divider()

country = (
    df.groupby("Country", as_index=False)
    ["Sales"].sum()
    .nlargest(15, "Sales")
    .sort_values("Sales")
)

fig = px.bar(
    country,
    x="Sales",
    y="Country",
    orientation="h",
    title="Top 15 Countries by Sales",
    color="Sales",
    color_continuous_scale="Blues",
    template="plotly_white"
)

st.plotly_chart(fig, width="stretch")

st.subheader("Regional Performance")

regional = (
    df.groupby("Region", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique")
    )
    .sort_values("Sales", ascending=False)
)

st.dataframe(
    regional,
    width="stretch",
    hide_index=True
)

render_footer()
