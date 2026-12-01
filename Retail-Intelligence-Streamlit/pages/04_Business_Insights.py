
import streamlit as st

from src.core.insights import generate_insights
from src.core.analytics import calculate_kpis

from src.ui.data_context import initialize_page
from src.ui.components import render_footer


df = initialize_page("Business Insights")

kpis = calculate_kpis(df)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Profit Margin",
    f"{kpis['Profit Margin (%)']:.2f}%"
)

col2.metric(
    "Loss-Making Records",
    f"{kpis['Loss Records']:,}"
)

col3.metric(
    "Loss Rate",
    f"{kpis['Loss Rate (%)']:.2f}%"
)

st.divider()


# Original rule-based insights engine

insights = generate_insights(df)

st.markdown(insights)

st.divider()

st.subheader("Recommended Business Actions")

st.markdown(
    """
    - Review low-margin product categories.
    - Investigate loss-making products.
    - Evaluate discount effectiveness.
    - Monitor regional sales performance.
    - Prioritize profitable business segments.
    """
)

st.caption(
    "Insights are generated using deterministic "
    "business rules and statistical calculations."
)

render_footer()
