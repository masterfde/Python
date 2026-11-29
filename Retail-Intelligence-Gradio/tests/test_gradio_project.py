import pandas as pd
import pytest
from src.core.analytics import calculate_kpis
from src.core.filters import apply_filters


def test_weighted_margin():
    df = pd.DataFrame({'Sales':[100,300], 'Profit':[20,-10], 'Order ID':['A','A'], 'Customer ID':['C','C'], 'Product ID':['P','Q'], 'Quantity':[1,2], 'Shipping Cost':[0,5], 'Discount':[0,.1]})
    k = calculate_kpis(df)
    assert k['Profit Margin (%)'] == 2.5
    assert k['Unique Order IDs'] == 1
    assert k['Loss Records'] == 1


def test_filters():
    df = pd.DataFrame({'Year':[2013,2014], 'Category':['A','B']})
    assert len(apply_filters(df,['2014'],['B'])) == 1
    assert apply_filters(df,['2014'],['A']).empty


@pytest.fixture
def app_module():
    from src.core.analytics import PROCESSED_FILE
    if not PROCESSED_FILE.exists():
        pytest.skip('Local dataset not distributed through GitHub')
    from apps import gradio_app
    return gradio_app


def test_baseline(app_module):
    k = calculate_kpis(app_module.DATA)
    assert (k['Total Records'], k['Total Sales'], k['Total Profit']) == (51290,12642905,1467457.29)
    assert k['Profit Margin (%)'] == 11.61


def test_gradio_callbacks(app_module):
    m = app_module
    assert m.build_app().title == 'Retail intelligence (Using Gradio) | V1.0'
    result = m.refresh_dashboard(['2014'],[],[],[])
    assert len(result) == 30
    assert '4,300,041.00' in result[0]
    assert len(m.refresh_dashboard(['1900'],[],[],[])) == 30
    path = m.download_annual(result[-1])
    assert pd.read_csv(path)['Year'].tolist() == [2014]
