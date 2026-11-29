# Retail Intelligence (Using Gradio) | V1.0

**Interactive retail analytics · Business intelligence · Python application engineering**

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white) ![Gradio](https://img.shields.io/badge/Gradio-6.x-F97316) ![Pandas](<https://img.shields.io/badge/Pandas-Data%20Processing-150458?logo=pandas>) ![Plotly](https://img.shields.io/badge/Plotly-Visualization-3F4F75?logo=plotly) ![Tests](<https://img.shields.io/badge/Local%20tests-4%20passed-16803C>) ![Version](https://img.shields.io/badge/Release-V1.0-2563EB)

Designed & developed by **Raj Kumar Master Meitei** | Independent technical capstone

## Project overview

I developed Retail Intelligence to turn retail transaction data into a practical decision-support application. Instead of delivering a static notebook or spreadsheet, I wanted users to explore sales, profitability, regional performance and customer segments through a single interactive interface.

The project combines data preparation, business-rule validation, statistical analysis, visualization and application delivery. The analytical engine is separated from the Gradio interface to make the code easier to maintain, test and reuse.

## Application preview

![Retail Intelligence executive dashboard](demo/retail_dashboard.png)

### Watch the working application

[**▶ Watch / download the application demonstration (MP4)**](demo/Retail_Intelligence_Client_Demo.mp4)

The recorded walkthrough demonstrates the dashboard, dynamic filters, analytical tabs and reporting workflow. Open the video file on GitHub or download it for playback.

## Business problem and solution

Retail teams need to understand not only how much they sell, but where margins are under pressure and which products, markets or segments contribute to performance. Reviewing individual transactions manually makes these patterns difficult to identify.

| Business requirement                  | Implemented capability                               |
| ------------------------------------- | ---------------------------------------------------- |
| Monitor overall performance           | Six executive KPI cards                              |
| Compare sales across periods          | Annual and weekly trend analysis                     |
| Identify weak profitability           | Loss-making product analysis and margin comparisons  |
| Explore business segments             | Year, category, region and customer segment filters  |
| Investigate statistical relationships | Correlation, distribution and scatter visualizations |
| Share analytical results              | Filtered transaction and annual summary CSV exports  |

## Dataset and baseline performance

**Dataset:** Global Superstore — reported years 2011–2014.

| Business metric            | Baseline result |
| -------------------------- | --------------: |
| Transaction line items     |          51,290 |
| Distinct orders            |          25,035 |
| Distinct customers         |           4,873 |
| Distinct products          |          10,292 |
| Total sales                |   12,642,905.00 |
| Total profit               |    1,467,457.29 |
| Weighted profit margin     |          11.61% |
| Average order value        |          505.01 |
| Loss-making line items     |          12,544 |
| Loss-making line item rate |          24.46% |

Amounts are shown in dataset units because the currency has not been verified.

### Selected analytical findings

- Reported annual sales increased from approximately 2.26 million in 2011 to 4.30 million in 2014.
- Technology recorded a weighted margin of approximately 13.99%, compared with 6.94% for Furniture.
- Approximately one in four transaction line items recorded a loss, highlighting the value of profitability analysis alongside revenue monitoring.
- Discount and profit showed a negative Pearson correlation (approximately −0.316). This is an exploratory relationship, not evidence of causation.

## Application capabilities

| Module               | Functionality                                                                                    |
| -------------------- | ------------------------------------------------------------------------------------------------ |
| Overview             | Executive KPIs, annual trends, category contribution, regional performance and business insights |
| Sales                | Weekly trends and annual, category, regional and segment summaries                               |
| Profitability        | Profit status distribution, sales–profit scatter and top/loss-making products                   |
| Statistical Analysis | Histograms, box plots, correlation heatmap and descriptive statistics                            |
| Data & Reports       | Filtered data preview and downloadable CSV reports                                               |

The application provides eleven visualizations, four multi-select filters, reset controls and session-specific applied filter selections. Report exports use the applied selection so that downloaded results correspond to the displayed dashboard.

## Why Gradio?

Gradio was selected for V1.0 because it allows the analytical workflow to be delivered as a browser-based application without building a separate JavaScript frontend.

| Advantage                    | Relevance to this project                                                                             |
| ---------------------------- | ----------------------------------------------------------------------------------------------------- |
| Python-native development    | Connects existing analytical functions directly to the interface                                      |
| Rapid prototyping            | Shortens the path from business requirement to demonstrable application                               |
| Blocks API                   | Supports custom layouts, tabs, KPI cards and grouped controls                                         |
| Event-driven callbacks       | Connects filter and reset actions to analytical calculations                                          |
| Session state                | Maintains applied filter selections for consistent reporting                                          |
| Visualization integration    | Displays Plotly and Matplotlib figures alongside data tables                                          |
| Built-in components          | Provides dropdowns, buttons, HTML, dataframes and file downloads                                      |
| Browser-based delivery       | Users interact with the application without editing Python code                                       |
| Custom styling               | Supports a branded dashboard through CSS and themes                                                   |
| API and sharing capabilities | Provides options for future integration and demonstration; public sharing is disabled in this release |
| Maintainability              | Allows UI callbacks to remain separate from reusable analytical modules                               |

Gradio is particularly useful for rapid client demonstrations, analytical prototypes and model interfaces. Production deployment would require additional authentication, authorization, security, observability and scalability controls.

## System architecture

```mermaid
flowchart TD
    A[Global Superstore CSV] --> B[Data ingestion]
    B --> C[Validation and preprocessing]
    C --> D[Processed dataset]
    D --> E[Filtering and analytics engine]
    U[User filter selection] --> F[Gradio callbacks]
    F --> E
    E --> G[KPI and statistical calculations]
    E --> H[Charts and business insights]
    G --> I[Interactive dashboard]
    H --> I
    F --> J[Applied filter state]
    J --> K[CSV reporting]
    D --> K
    K --> L[Downloadable reports]
```

## Technology stack

| Layer                     | Technology               |
| ------------------------- | ------------------------ |
| Programming               | Python                   |
| Application interface     | Gradio Blocks, HTML, CSS |
| Data manipulation         | Pandas, NumPy            |
| Interactive visualization | Plotly                   |
| Statistical visualization | Matplotlib, Seaborn      |
| Data storage and exchange | CSV, local filesystem    |
| Testing                   | Pytest                   |
| Version control           | Git, GitHub              |

## Project structure

```text
Retail-Intelligence-Gradio/
├── apps/
│   ├── __init__.py
│   └── gradio_app.py          # Interface and callbacks
├── data/
│   ├── raw/                  # Source CSV (local)
│   └── processed/            # Generated dataset (local)
├── demo/
│   ├── retail_dashboard.png
│   └── Retail_Intelligence_Client_Demo.mp4
├── src/
│   ├── __init__.py
│   └── core/
│       ├── __init__.py
│       ├── data_loader.py
│       ├── preprocessing.py
│       ├── analytics.py
│       ├── filters.py
│       ├── visualizations.py
│       ├── insights.py
│       └── reporting.py
├── tests/
│   └── test_gradio_project.py
├── app.py
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
└── README.md
```

Generated datasets and reports are local runtime artifacts, not required source-code commits.

## Installation and execution

Python 3.13 is recommended (local validation used Python 3.13.5). Run the following in Windows Command Prompt:

```cmd
git clone https://github.com/masterfde/Python.git
cd Python\Retail-Intelligence-Gradio
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

Obtain a compatible Global Superstore CSV from its original source, verify its usage permissions and place one CSV in `data/raw/`. The original dataset redistribution licence has not been verified; alternative dataset variants may require schema changes.

```cmd
python -m src.core.preprocessing
python app.py
```

Open the local URL displayed in the terminal. If port 7860 is occupied in your copy of the launcher, remove the fixed `server_port` argument or choose another available port. Public sharing is disabled by default.

## Testing and validation

```cmd
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

Local Windows validation recorded **4 passed, 0 failed, 1 non-fatal Seaborn warning in 7.97 seconds**.

| Test                      | Validation                                                               |
| ------------------------- | ------------------------------------------------------------------------ |
| `test_weighted_margin`  | Weighted margin, distinct orders and loss count                          |
| `test_filters`          | Matching and empty filter selections                                     |
| `test_baseline`         | Dataset totals and baseline margin                                       |
| `test_gradio_callbacks` | Dashboard construction, filtered output, empty results and annual export |

Dataset-dependent tests skip when the processed CSV is absent. These results describe the tested local build, not a live CI certification.

## Data quality and analytical rules

- Validate required columns, numeric values, identifiers, discount bounds and week ranges before analysis.
- Preserve negative profits and distinguish profitable, loss-making and break-even line items.
- Calculate weighted margin as total profit / total sales × 100; count orders using distinct IDs rather than transaction rows.
- Use reported year and week because the original order and shipping date fields are unusable. The weekly calendar convention is unverified.
- Limit scatter plots to a reproducible sample of up to 10,000 records.
- Generate rule-based insights from analytical results; no LLM or machine-learning model is used in V1.0.

## Engineering and portfolio relevance

This capstone demonstrates the complete path from a business question to an interactive technical deliverable:

| Competency                   | Evidence in the project                                                              |
| ---------------------------- | ------------------------------------------------------------------------------------ |
| Business analysis            | Requirements translated into KPIs, filters and reporting workflows                   |
| Data engineering             | CSV ingestion, validation and reproducible preprocessing                             |
| Data science                 | Exploratory statistics, correlation and profitability analysis                       |
| Application engineering      | Modular Gradio interface and event-driven callbacks                                  |
| Software quality             | Automated tests, dependency management and separation of concerns                    |
| Forward deployed engineering | Business-to-technical translation, rapid prototyping and demonstrable user workflows |

## Scope and future development

V1.0 is a standalone, local Gradio application. It is not a production-hardened enterprise platform or an AI-powered prediction system. Streamlit and React implementations are planned as separate projects, keeping this repository folder focused on Gradio.

## Developer

**Raj Kumar Master Meitei**
Data Science · Business Intelligence · Applied AI Engineering

[GitHub profile](https://github.com/masterfde)

Independent portfolio project | 2026
