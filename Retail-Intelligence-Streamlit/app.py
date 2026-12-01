
import pandas as pd
import streamlit as st
import plotly.express as px

from src.core.analytics import calculate_kpis

from src.ui.data_context import initialize_page
from src.ui.components import (
    render_kpi_cards,
    render_footer
)


# Application initialization

df = initialize_page("Executive Dashboard")


# Business KPI calculations

kpis = calculate_kpis(df)


# Executive KPI cards

metrics = [
    {
        "label": "Total Sales",
        "value": f"{kpis['Total Sales']:,.2f}"
    },
    {
        "label": "Total Profit",
        "value": f"{kpis['Total Profit']:,.2f}"
    },
    {
        "label": "Profit Margin",
        "value": f"{kpis['Profit Margin (%)']:.2f}%"
    },
    {
        "label": "Total Orders",
        "value": f"{kpis['Unique Order IDs']:,}"
    },
    {
        "label": "Total Customers",
        "value": f"{kpis['Unique Customer IDs']:,}"
    },
    {
        "label": "Total Products",
        "value": f"{kpis['Unique Product IDs']:,}"
    },
    {
        "label": "Average Order Value",
        "value": f"{kpis['Average Order Value']:,.2f}"
    },
    {
        "label": "Total Quantity",
        "value": f"{kpis['Total Quantity']:,}"
    },
    {
        "label": "Average Discount",
        "value": f"{kpis['Average Discount (%)']:.2f}%"
    },
    {
        "label": "Total Shipping Cost",
        "value": f"{kpis['Total Shipping Cost']:,.2f}"
    },
    {
        "label": "Loss-Making Records",
        "value": f"{kpis['Loss Records']:,}"
    },
    {
        "label": "Loss Rate",
        "value": f"{kpis['Loss Rate (%)']:.2f}%"
    }
]

render_kpi_cards(metrics)

st.caption(
    "Financial values are displayed in dataset units."
)

st.divider()


# Common chart configuration

def display_chart(fig):

    fig.update_layout(
        template="plotly_white",
        margin=dict(l=20, r=20, t=50, b=20),
        height=380,
        legend_title_text=""
    )

    st.plotly_chart(
        fig,
        width="stretch",
        config={"displaylogo": False}
    )


# Annual business performance

st.subheader("Annual Business Performance")

annual = (
    df.groupby("Year", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .sort_values("Year")
)

annual["Year"] = annual["Year"].astype(str)

left, right = st.columns(2)

with left:

    fig = px.bar(
        annual,
        x="Year",
        y="Sales",
        title="Annual Sales Performance",
        color_discrete_sequence=["#2563EB"],
        text_auto=".3s"
    )

    display_chart(fig)

with right:

    fig = px.line(
        annual,
        x="Year",
        y="Profit",
        markers=True,
        title="Annual Profit Performance",
        color_discrete_sequence=["#059669"]
    )

    display_chart(fig)


# Category and regional intelligence

st.divider()
st.subheader("Category & Regional Intelligence")

category = (
    df.groupby("Category", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
)

region = (
    df.groupby("Region", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .sort_values("Sales")
)

left, right = st.columns(2)

with left:

    fig = px.bar(
        category,
        x="Category",
        y=["Sales", "Profit"],
        barmode="group",
        title="Category Performance",
        color_discrete_sequence=[
            "#2563EB", "#059669"
        ]
    )

    display_chart(fig)

with right:

    fig = px.bar(
        region,
        x="Sales",
        y="Region",
        orientation="h",
        title="Regional Sales Performance",
        color_discrete_sequence=["#6366F1"]
    )

    display_chart(fig)


# Customer and profitability intelligence

st.divider()
st.subheader("Customer & Profitability Intelligence")

segment = (
    df.groupby("Segment", as_index=False)
    ["Sales"].sum()
)

profitability = pd.DataFrame({
    "Status": [
        "Profitable",
        "Loss Making",
        "Break Even"
    ],
    "Records": [
        kpis["Profitable Records"],
        kpis["Loss Records"],
        kpis["Break-even Records"]
    ]
})

left, right = st.columns(2)

with left:

    if (
        (segment["Sales"] >= 0).all()
        and segment["Sales"].sum() > 0
    ):

        fig = px.pie(
            segment,
            names="Segment",
            values="Sales",
            hole=0.55,
            title="Customer Segment Contribution",
            color_discrete_sequence=[
                "#2563EB",
                "#0EA5E9",
                "#6366F1"
            ]
        )

    else:

        fig = px.bar(
            segment,
            x="Segment",
            y="Sales",
            title="Customer Segment Contribution"
        )

    display_chart(fig)

with right:

    fig = px.pie(
        profitability,
        names="Status",
        values="Records",
        hole=0.55,
        title="Transaction Profitability",
        color="Status",
        color_discrete_map={
            "Profitable": "#059669",
            "Loss Making": "#DC2626",
            "Break Even": "#94A3B8"
        }
    )

    display_chart(fig)


# Filtered data explorer

st.divider()
st.subheader("Filtered Data Explorer")

preview_columns = [
    "Year",
    "Category",
    "Sub-Category",
    "Region",
    "Segment",
    "Sales",
    "Profit",
    "Quantity",
    "Discount"
]

report_df = df[preview_columns].copy()

st.dataframe(
    report_df,
    width="stretch",
    hide_index=True,
    height=350
)


# CSV report download

csv_data = report_df.to_csv(
    index=False
).encode("utf-8-sig")

st.download_button(
    label="Download Filtered Report (CSV)",
    data=csv_data,
    file_name="retail_intelligence_report.csv",
    mime="text/csv",
    width="stretch"
)


# Application footer

render_footer()
