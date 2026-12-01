
import pytest

from src.core.data_loader import load_data
from src.core.preprocessing import preprocess_data
from src.core.filters import apply_filters


@pytest.fixture(scope="module")
def dataset():

    return preprocess_data(load_data())


def test_year_filter(dataset):

    result = apply_filters(
        dataset,
        years=[2014]
    )

    assert not result.empty
    assert (result["Year"] == 2014).all()


def test_category_filter(dataset):

    result = apply_filters(
        dataset,
        categories=["Technology"]
    )

    assert not result.empty
    assert (result["Category"] == "Technology").all()


def test_multiple_filters(dataset):

    result = apply_filters(
        dataset,
        years=[2014],
        categories=["Technology"]
    )

    assert not result.empty
    assert (result["Year"] == 2014).all()
    assert (result["Category"] == "Technology").all()


def test_empty_result(dataset):

    result = apply_filters(
        dataset,
        years=[1900]
    )

    assert result.empty


def test_reset_filters(dataset):

    result = apply_filters(dataset)

    assert len(result) == len(dataset)
