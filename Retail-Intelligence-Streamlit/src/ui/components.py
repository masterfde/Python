
import streamlit as st


# ==================================================
# Application Header
# ==================================================

def render_header():

    st.html("""
    <div style="
        background: linear-gradient(120deg, #0F172A, #1E3A8A);
        padding: 28px 32px;
        border-radius: 14px;
        margin-bottom: 20px;
        color: white;
    ">
        <div style="
            font-size: 12px;
            letter-spacing: 2px;
            color: #BFDBFE;
            margin-bottom: 8px;
        ">
            BUSINESS INTELLIGENCE PLATFORM
        </div>

        <div style="
            font-size: 32px;
            font-weight: 700;
            color: #FFFFFF;
        ">
            Retail Intelligence
        </div>

        <div style="
            font-size: 15px;
            color: #DBEAFE;
            margin-top: 6px;
        ">
            Enterprise Retail Analytics &amp; Decision Support System
        </div>

        <div style="
            margin-top: 16px;
            font-size: 12px;
            color: #BFDBFE;
        ">
            STREAMLIT EDITION | VERSION 2.0
        </div>
    </div>
    """)


# ==================================================
# Executive KPI Cards
# ==================================================

def render_kpi_cards(metrics):

    cards_per_row = 3

    for index in range(
        0, len(metrics), cards_per_row
    ):

        columns = st.columns(cards_per_row)

        current_metrics = metrics[
            index:index + cards_per_row
        ]

        for column, metric in zip(
            columns, current_metrics
        ):

            with column:

                st.metric(
                    label=metric["label"],
                    value=metric["value"],
                    delta=metric.get("delta")
                )


# ==================================================
# Section Heading
# ==================================================

def render_section(title, description=None):

    st.subheader(title)

    if description:
        st.caption(description)


# ==================================================
# Application Footer
# ==================================================

def render_footer():

    st.divider()

    st.html("""
    <div style="
        text-align: center;
        padding: 24px;
        color: #64748B;
        font-size: 13px;
    ">
        <div style="
            font-size: 16px;
            font-weight: 700;
            color: #0F172A;
            margin-bottom: 8px;
        ">
            Retail Intelligence V2.0
        </div>

        <p>
            Developed by Raj Kumar Master Meitei
        </p>

        <p>
            Python | Streamlit | Pandas |
            Plotly | Business Analytics
        </p>

        <p>
            Data Science &amp; Applied AI Portfolio
        </p>
    </div>
    """)
