
import streamlit as st


def apply_styles():

    st.markdown(
        """
        <style>

        /* Main application */

        .stApp {
            background-color: #F8FAFC;
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 1600px;
        }

        /* Sidebar */

        [data-testid="stSidebar"] {
            background-color: #EFF3F8;
            border-right: 1px solid #E2E8F0;
        }

        /* Typography */

        h1, h2, h3 {
            color: #0F172A;
            letter-spacing: -0.5px;
        }

        /* KPI cards */

        [data-testid="stMetric"] {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            padding: 20px;
            min-height: 110px;
            box-shadow: 0 3px 10px
                rgba(15, 23, 42, 0.04);
            transition: all 0.2s ease;
        }

        [data-testid="stMetric"]:hover {
            border-color: #2563EB;
            box-shadow: 0 5px 15px
                rgba(37, 99, 235, 0.10);
        }

        [data-testid="stMetricLabel"] {
            color: #64748B;
            font-size: 14px;
            font-weight: 500;
        }

        [data-testid="stMetricValue"] {
            color: #0F172A;
            font-size: 27px;
            font-weight: 700;
        }

        /* Plotly charts */

        [data-testid="stPlotlyChart"] {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            padding: 10px;
        }

        /* Data tables */

        [data-testid="stDataFrame"] {
            border-radius: 10px;
            overflow: hidden;
        }

        /* Buttons */

        .stButton > button,
        .stDownloadButton > button {
            border-radius: 8px;
            font-weight: 600;
            min-height: 42px;
            border: 1px solid #CBD5E1;
        }

        .stButton > button:hover,
        .stDownloadButton > button:hover {
            border-color: #2563EB;
            color: #2563EB;
        }

        /* Horizontal dividers */

        hr {
            border-color: #E2E8F0;
        }

        </style>
        """,
        unsafe_allow_html=True
    )
