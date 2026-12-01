
from pathlib import Path

import pandas as pd
import pytest

from src.core.data_loader import load_data
from src.core.preprocessing import preprocess_data


DATA_PATH = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "raw"
    / "Global Superstore.csv"
)


@pytest.fixture(scope="module")
def dataset():
    return load_data(DATA_PATH)


def test_dataset_exists():
    assert DATA_PATH.is_file()


def test_dataset_shape(dataset):
    assert dataset.shape == (51290, 27)


def test_required_columns(dataset):

    required_columns = {
        "Row ID",
        "Order ID",
        "Customer ID",
        "Product ID",
        "Sales",
        "Profit",
        "Quantity",
        "Discount",
        "Year",
        "Category",
        "Region",
        "Segment"
    }

    assert required_columns.issubset(dataset.columns)


def test_unique_row_ids(dataset):
    assert dataset["Row ID"].is_unique
    assert dataset["Row ID"].notna().all()


def test_numeric_columns(dataset):

    columns = [
        "Sales",
        "Profit",
        "Quantity",
        "Discount"
    ]

    for column in columns:

        values = pd.to_numeric(
            dataset[column],
            errors="coerce"
        )

        assert values.notna().all()


def test_year_range(dataset):

    years = pd.to_numeric(dataset["Year"])

    assert set(years.unique()) == {
        2011, 2012, 2013, 2014
    }
