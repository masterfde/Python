# Retail intelligence (Using Gradio) | V1.0

Designed & developed by Raj Kumar Master Meitei — independent portfolio project.

A Python-native retail business intelligence dashboard built with Gradio Blocks. It helps retail managers monitor sales, profitability, customer segments and regional performance without manually maintaining spreadsheet charts.

## Run locally

Python 3.12 or 3.13 is recommended. From the project root in Windows CMD:

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:7860. The server is local only by default.

The local distribution contains raw and processed Global Superstore CSV files. Git ignores both; verify the original dataset licence before redistribution. For a clone without data, obtain the compatible source CSV, place it in `data/raw/`, then run `python -m src.core.preprocessing` before launching.

## Features

- Six executive KPIs, four multi-select filters, five analytical tabs and eleven charts.
- Gradio Blocks, Plot, Dataframe, HTML, Dropdown, File and State components.
- Session-specific applied filter selection ensures exports match displayed results.
- Plotly interactive charts, Seaborn correlation heatmap and Matplotlib histogram.
- Rule-based business insights; no AI model is used.

## Architecture

`app.py` launches `apps/gradio_app.py`; `src/core/` contains ingestion, preprocessing, analytics, filters, visualization, insights and reporting. Generated reports are created on demand under `reports/` and excluded from Git.

## Data and business rules

The supplied dataset has 51,290 line items, sales of 12,642,905.00 and profit of 1,467,457.29. Currency is unverified. Weighted margin is total profit / total sales × 100; order counts are distinct IDs and not additive across categories. Negative profits are preserved. The original date columns are unusable, so analysis uses reported year and week rather than invented dates. Weekly calendar convention is unverified. Scatter plots sample at most 10,000 records. Correlation does not establish causation.

## Tests

```cmd
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

Dataset-dependent tests skip when the processed CSV is absent. To regenerate standalone charts, run `python -m src.core.visualizations`.

## Why Gradio

Blocks and Python callbacks make interactive analytics straightforward without a separate JavaScript frontend. Session state and event wiring support consistent filters and downloads. This is a local portfolio application, not a hardened multi-user enterprise deployment.
