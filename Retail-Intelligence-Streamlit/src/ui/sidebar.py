
import streamlit as st


FILTER_COLUMNS = {
    "Year": "year",
    "Category": "category",
    "Region": "region",
    "Segment": "segment"
}


def reset_filters():
    for key in FILTER_COLUMNS.values():
        st.session_state[f"filter_{key}"] = []


def render_sidebar(df):
    with st.sidebar:
        st.title("Retail Intelligence")
        st.caption("Streamlit Edition | V2.0")

        st.divider()
        st.subheader("Global Filters")

        selections = {}

        for column, key in FILTER_COLUMNS.items():
            options = sorted(
                df[column].dropna().unique().tolist()
            )

            selections[column] = st.multiselect(
                label=column,
                options=options,
                key=f"filter_{key}",
                placeholder=f"All {column}s"
            )

        st.button(
            "Reset All Filters",
            on_click=reset_filters,
            use_container_width=True
        )

        st.caption(
            "An empty selection includes all available values."
        )

        st.divider()

        st.subheader("Dataset Information")
        st.write(f"Total Records: {len(df):,}")
        st.write(f"Total Columns: {len(df.columns)}")

        st.divider()
        st.caption("Global Superstore Dataset")

    return selections
