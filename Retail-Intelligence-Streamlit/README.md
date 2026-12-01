# Retail Intelligence | Streamlit V2.0

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-V2.0-FF4B4B?logo=streamlit&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-Analytics-150458?logo=pandas) ![Plotly](https://img.shields.io/badge/Plotly-Interactive-3F4F75?logo=plotly) ![Pytest](https://img.shields.io/badge/Pytest-19_test_cases-0A9EDC?logo=pytest)

A retail business intelligence capstone built to explore sales, profitability and customer segments through a multipage Streamlit interface. This edition reuses the analytical engine from my earlier [Gradio project](../Retail-Intelligence-Gradio).

**Developer:** Raj Kumar Master Meitei | [GitHub](https://github.com/masterfde)

## Dashboard and demo

[Watch or download the application walkthrough (MP4)](demo/retail_intelligence_demo.mp4)

![Executive dashboard](demo/executive_dashboard.png)

## Features

| Page                   | Functionality                                                 |
| ---------------------- | ------------------------------------------------------------- |
| Executive Dashboard    | 12 KPIs, six charts, filtered data and CSV export             |
| Sales Analytics        | Category, subcategory, country and regional performance       |
| Profitability Analysis | Margins, losses and discount analysis                         |
| Statistical Analysis   | Descriptive statistics, correlation, histograms and box plots |
| Business Insights      | Deterministic business rules and suggested actions            |
| Data and Reports       | Filtered CSV and Excel exports                                |

Year, category, region and segment filters are available on analytical pages. Cross-page filter persistence is not guaranteed by the current implementation.

## Architecture

```mermaid
flowchart TD
 A[Global Superstore CSV] --> B[Data loader and preprocessing]
 B --> C[Cached Streamlit data context]
 C --> D[Core filters]
 D --> E[Core KPIs and insights]
 D --> F[Page-specific analytics and charts]
 E --> G[Streamlit dashboard]
 F --> G
 F --> H[CSV and Excel exports]
```

```text
Retail-Intelligence-Streamlit/
├── app.py
├── .streamlit/config.toml
├── src/core/           # Reusable analytical functions
├── src/ui/             # Data context and UI components
├── pages/              # Five additional pages
├── tests/              # Data quality, KPI and filter tests
├── data/raw/           # Place source CSV here
├── data/processed/     # Local processed data
├── demo/               # Screenshot and video
├── requirements.txt
└── requirements-dev.txt
```

## Dataset and baseline findings

Global Superstore, 2011–2014, 51,290 line items. The specific CSV variant requires `Year` and `weeknum` as well as transaction, product, customer, geographic and financial fields. See `src/core/preprocessing.py` for required columns. The original dataset is not redistributed because its licence has not been verified. Obtain an authorized copy of the matching dataset and save it as `data/raw/Global Superstore.csv`.

| Metric                 |        Baseline |
| ---------------------- | --------------: |
| Sales                  |   12,642,905.00 |
| Profit                 |    1,467,457.29 |
| Profit margin          |          11.61% |
| Unique orders          |          25,035 |
| Unique customers       |           4,873 |
| Unique products        |          10,292 |
| Loss-making line items | 12,544 (24.46%) |

Technology leads category sales; Furniture has the lowest category margin (6.94%). 2014 is the highest sales year. Financial amounts are in dataset units, not an assumed currency. Unreliable date fields are excluded; year and week are used instead. Insights are rule-based, not generative AI or predictive models.

## Local setup (Windows CMD)

From this project folder, using Python 3.13:

```cmd
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

Place the matching dataset at the path above, then run:

```cmd
python -m streamlit run app.py
```

Open http://localhost:8501.

## Testing

With the matching dataset installed:

```cmd
python -m pip install -r requirements-dev.txt
python -m pytest -v
python -m pip check
```

The suite contains 19 dataset-dependent tests (6 data quality, 8 KPI regression, 5 filter tests). Baseline assertions are specific to the original dataset.

## Roadmap

- V1: Gradio prototype.
- V2: Streamlit multipage analytics.
- V3 (planned): React and FastAPI implementation.

The project is a portfolio demonstration, not a production retail system. No software or dataset redistribution licence is asserted here.
