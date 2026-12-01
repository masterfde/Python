
from pathlib import Path

import streamlit as st

from src.core.data_loader import load_data as load_raw_data
from src.core.preprocessing import preprocess_data
from src.core.filters import apply_filters

from src.ui.styles import apply_styles
from src.ui.sidebar import render_sidebar
from src.ui.components import render_header


BASE_DIR = Path(__file__).resolve().parents[2]

DATA_PATH = (
    BASE_DIR / "data" / "raw" / "Global Superstore.csv"
)


@st.cache_data(show_spinner="Loading retail dataset...")
def load_data(file_path, modified_time):

    raw_df = load_raw_data(file_path)

    processed_df = preprocess_data(raw_df)

    return processed_df


def get_filtered_data(df):

    selections = render_sidebar(df)

    return apply_filters(
        df,
        years=selections.get("Year"),
        categories=selections.get("Category"),
        regions=selections.get("Region"),
        segments=selections.get("Segment")
    )


def initialize_page(title):

    st.set_page_config(
        page_title=f"{title} | Retail Intelligence",
        page_icon="📊",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    apply_styles()

    try:

        df = load_data(
            DATA_PATH,
            DATA_PATH.stat().st_mtime_ns
        )

    except Exception as error:

        st.error(f"Dataset loading failed: {error}")
        st.stop()

    filtered_df = get_filtered_data(df)

    render_header()

    st.title(title)

    st.caption(
        f"Displaying {len(filtered_df):,} "
        f"of {len(df):,} transaction records"
    )

    if filtered_df.empty:

        st.warning(
            "No records match the selected filters."
        )

        st.stop()

    return filtered_df
