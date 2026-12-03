# Automated Analytical Insights for Any CSV Dataset

![Python](https://img.shields.io/badge/Python-3.11--3.13-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458?logo=pandas&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Local_LLM-000000?logo=ollama&logoColor=white)
![Gemma](https://img.shields.io/badge/Gemma_3-270M-4285F4)
![Gradio](https://img.shields.io/badge/Gradio-Interface-FF7C00?logo=gradio&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-Visualization-4C72B0)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Charts-2878A0)
![Version](https://img.shields.io/badge/Version-1.0-green)

**Upload. Analyse. Visualise. Discover.**

## Project overview

A local AI-powered exploratory data analysis (EDA) application built with Python, Gradio and Ollama. Upload a standard CSV dataset to obtain a data quality report, descriptive statistics, numeric distributions, a correlation heatmap and AI-generated observations using Gemma 3 (270M).

## Objective

The project reduces repetitive initial data exploration by combining statistical analysis, automated preprocessing, visualization and local LLM inference in a single interface. It is intended for exploratory analysis rather than validated decision-making or production-scale processing.

## System architecture and workflow

```mermaid
flowchart TD
    A[CSV Dataset Upload] --> B[Pandas Validation and Profiling]
    B --> C[Median and Mode Imputation]
    C --> D[Statistical Report]
    C --> E[Seaborn and Matplotlib Charts]
    D --> F[Ollama - Gemma 3 270M]
    D --> G[Gradio Results]
    E --> G
    F --> G
    classDef input fill:#DBEAFE,stroke:#2563EB,color:#172554
    classDef process fill:#F1F5F9,stroke:#64748B,color:#0F172A
    classDef ai fill:#EDE9FE,stroke:#7C3AED,color:#2E1065
    classDef output fill:#DCFCE7,stroke:#16A34A,color:#14532D
    class A input
    class B,C,D,E process
    class F ai
    class G output
```

## Key features

| Feature                 | Description                                                                                                         |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------- |
| CSV ingestion           | Upload a standard comma-delimited CSV through Gradio.                                                               |
| Data profiling          | Inspect data types, duplicate counts and missing values before and after cleaning.                                  |
| Automated preprocessing | Median imputation for numeric columns and mode imputation for other columns. Entirely empty columns remain missing. |
| Statistical analysis    | Generate descriptive statistics for the dataset.                                                                    |
| Data visualization      | Numeric distributions and a correlation heatmap, with charts limited to the first 12 numeric columns.               |
| AI insights             | Interpret a statistical report using Ollama and Gemma 3:270m.                                                       |
| Graceful fallback       | Statistical results remain available when Ollama is unavailable.                                                    |
| Local execution         | No public share link or cloud LLM API required.                                                                     |

## Technology stack

| Technology   | Purpose                                  |
| ------------ | ---------------------------------------- |
| Python       | Application development                  |
| Pandas       | Data processing and statistical analysis |
| Seaborn      | Statistical visualization                |
| Matplotlib   | Chart generation                         |
| Gradio       | Interactive user interface               |
| Ollama       | Local LLM inference                      |
| Gemma 3:270m | AI-generated analytical observations     |

## Getting started (Windows CMD)

Install Python 3.11–3.13 and [Ollama](https://ollama.com/download) first. Open a terminal inside the project folder.

### 1. Create and activate a virtual environment

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

### 2. Install dependencies

```cmd
python -m pip install -r requirements.txt
```

### 3. Configure the local AI model

```cmd
ollama pull gemma3:270m
ollama list
```

Ensure the Ollama desktop application or `ollama serve` is running.

### 4. Launch the application

```cmd
python app.py
```

Open the local URL printed by Gradio in your browser.

## How to use

1. Upload a CSV file through the Gradio interface.
2. Submit the dataset for analysis.
3. Review the data quality report and descriptive statistics.
4. Explore the generated charts and correlation heatmap where applicable.
5. Review AI-generated observations and verify them against the statistical report.

Use `data/sample.csv`, a synthetic dataset, to try the application.

## Repository structure

```text
Automated_Analytical_Insights/
├── app.py
├── eda.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   └── sample.csv
├── notebooks/
│   └── code.ipynb
└── tests/
    └── test_eda.py
```

## Testing

Run the included unit tests from the project directory:

```cmd
python -m unittest discover -s tests
```

For end-to-end validation, launch Gradio, upload the sample CSV and confirm that statistical results, charts and AI observations are displayed. Test with Ollama unavailable to check the fallback behavior.

## Troubleshooting

| Issue                   | Resolution                                                                                          |
| ----------------------- | --------------------------------------------------------------------------------------------------- |
| Model not found (404)   | Run `ollama pull gemma3:270m` and verify with `ollama list`.                                    |
| Ollama connection error | Start the Ollama desktop application or run `ollama serve` if the service is not already running. |
| Missing Python package  | Run `python -m pip install -r requirements.txt` in the active environment.                        |
| CSV parsing error       | Verify that the input is a valid comma-delimited CSV readable by Pandas.                            |
| Public share link error | Keep Gradio configured with `share=False` for local execution.                                    |

## Potential use cases

- Initial exploration of business and retail datasets.
- Data quality assessment before further analysis.
- Exploratory analysis of research and public datasets.
- Rapid prototyping of local AI-assisted analytics workflows.

## Technical competencies demonstrated

- Python application development and modular data processing.
- Exploratory data analysis and statistical visualization.
- Local LLM integration and prompt-based insight generation.
- Interactive AI application development with Gradio.
- Dependency management, unit testing and technical documentation.

## Limitations

V1 accepts standard comma-delimited CSV files readable by Pandas. It is not a universal file parser. Large datasets may exhaust memory. Imputation can distort distributions and correlations; the source file is unchanged. The model receives a truncated statistical report, not the full dataset, and can produce inaccurate insights. Verify all AI observations against the report. Charts are limited to the first 12 numeric columns; temporary chart files are stored locally. No production authentication or deployment is included.

## Development roadmap

| Version        | Scope                                                                                                  |
| -------------- | ------------------------------------------------------------------------------------------------------ |
| V1.0           | CSV profiling, preprocessing, statistical analysis, numeric charts and local AI insights.              |
| V2.0 (planned) | Interactive column selection, categorical charts, downloadable reports and configurable preprocessing. |
| V3.0 (planned) | Larger-model selection, additional structured formats and deployment hardening.                        |

## Author

**Raj Kumar Master Meitei** — [GitHub](https://github.com/masterfde)

Data Science · Applied AI · Generative AI · Forward Deployed Engineering

---

*Built to explore the integration of traditional data analytics and local generative AI in a practical Python application.*
