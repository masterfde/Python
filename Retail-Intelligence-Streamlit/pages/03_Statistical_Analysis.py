
import streamlit as st
import plotly.express as px

from src.ui.data_context import initialize_page
from src.ui.components import render_footer


df = initialize_page("Statistical Analysis")

numeric_columns = [
    "Sales",
    "Profit",
    "Quantity",
    "Discount",
    "Shipping Cost"
]

st.subheader("Descriptive Statistics")

statistics = df[numeric_columns].describe().T

st.dataframe(
    statistics.round(3),
    width="stretch"
)

st.divider()

st.subheader("Correlation Analysis")

correlation = df[numeric_columns].corr()

fig = px.imshow(
    correlation,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    zmin=-1,
    zmax=1,
    title="Pearson Correlation Matrix",
    aspect="auto"
)

st.plotly_chart(fig, width="stretch")

st.divider()

st.subheader("Distribution Analysis")

selected_column = st.selectbox(
    "Select numerical variable",
    numeric_columns
)

left, right = st.columns(2)

with left:
    fig = px.histogram(
        df,
        x=selected_column,
        nbins=50,
        title=f"{selected_column} Distribution",
        template="plotly_white"
    )

    st.plotly_chart(fig, width="stretch")

with right:
    fig = px.box(
        df,
        y=selected_column,
        x="Category",
        color="Category",
        title=f"{selected_column} by Category",
        template="plotly_white"
    )

    st.plotly_chart(fig, width="stretch")

st.info(
    "Correlation indicates statistical association "
    "and does not establish causation."
)

render_footer()
