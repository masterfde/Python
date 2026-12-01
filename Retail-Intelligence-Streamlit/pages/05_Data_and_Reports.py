
from io import BytesIO

import pandas as pd
import streamlit as st

from src.ui.data_context import initialize_page
from src.ui.components import render_footer


df = initialize_page("Data & Reports")

report_columns = [
    "Year",
    "Category",
    "Sub-Category",
    "Country",
    "Region",
    "Segment",
    "Sales",
    "Profit",
    "Quantity",
    "Discount",
    "Shipping Cost"
]

report_df = df[report_columns].copy()

st.metric("Available Records", f"{len(report_df):,}")

st.subheader("Interactive Data Explorer")

st.dataframe(
    report_df,
    width="stretch",
    hide_index=True,
    height=450
)

st.divider()

st.subheader("Export Business Reports")


@st.cache_data
def convert_csv(data):
    return data.to_csv(
        index=False
    ).encode("utf-8-sig")


@st.cache_data
def convert_excel(data):

    output = BytesIO()

    summary = (
        data.groupby("Category", as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Quantity=("Quantity", "sum")
        )
    )

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        data.to_excel(
            writer,
            sheet_name="Transaction Data",
            index=False
        )

        summary.to_excel(
            writer,
            sheet_name="Category Summary",
            index=False
        )

    return output.getvalue()


left, right = st.columns(2)

with left:

    st.download_button(
        label="Download CSV Report",
        data=convert_csv(report_df),
        file_name="retail_intelligence_report.csv",
        mime="text/csv",
        width="stretch"
    )

with right:

    if st.button(
        "Prepare Excel Report",
        width="stretch"
    ):

        excel_data = convert_excel(report_df)

        st.download_button(
            label="Download Excel Report",
            data=excel_data,
            file_name="retail_intelligence_report.xlsx",
            mime=(
                "application/vnd.openxmlformats-"
                "officedocument.spreadsheetml.sheet"
            ),
            width="stretch"
        )

st.caption(
    "Reports reflect the selected global filters. "
    "Customer names and identifiers are excluded."
)

render_footer()
