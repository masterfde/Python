import pytest

from src.core.data_loader import load_data
from src.core.preprocessing import preprocess_data
from src.core.analytics import calculate_kpis


@pytest.fixture(scope="module")
def kpis():

    df = preprocess_data(load_data())

    return calculate_kpis(df)


def test_total_sales(kpis):

    assert kpis["Total Sales"] == pytest.approx(
        12642905.00, abs=0.01
    )


def test_total_profit(kpis):

    assert kpis["Total Profit"] == pytest.approx(
        1467457.29, abs=0.01
    )


def test_profit_margin(kpis):

    assert kpis["Profit Margin (%)"] == pytest.approx(
        11.61, abs=0.01
    )


def test_total_orders(kpis):

    assert kpis["Unique Order IDs"] == 25035


def test_total_customers(kpis):

    assert kpis["Unique Customer IDs"] == 4873


def test_total_products(kpis):

    assert kpis["Unique Product IDs"] == 10292


def test_total_quantity(kpis):

    assert kpis["Total Quantity"] == 178312


def test_profitability_distribution(kpis):

    assert kpis["Profitable Records"] == 38078
    assert kpis["Loss Records"] == 12544
    assert kpis["Break-even Records"] == 668

    total = (
        kpis["Profitable Records"]
        + kpis["Loss Records"]
        + kpis["Break-even Records"]
    )

    assert total == kpis["Total Records"]
