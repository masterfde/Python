# Automated Analytical Insights for Any CSV Dataset

**Upload. Analyse. Visualise. Discover.**

A local exploratory data analysis application built with Python, Gradio and Ollama. Upload a CSV to obtain a data quality report, descriptive statistics, numeric distributions, a correlation heatmap and AI-generated observations using Gemma 3 (270M).

## Workflow

```mermaid
flowchart TD
 A[CSV upload] --> B[Pandas validation and profiling]
 B --> C[Median and mode imputation]
 C --> D[Statistical report]
 C --> E[Seaborn and Matplotlib charts]
 D --> F[Ollama Gemma 3 270M]
 D --> G[Gradio results]
 E --> G
 F --> G
```

## Features
- CSV profiling, data types, duplicate counts and missing-value counts before and after cleaning.
- Median imputation for numeric columns and mode imputation for other columns; entirely empty columns remain missing.
- Descriptive statistics and visualizations for up to 12 numeric columns.
- Local AI interpretation with a fallback when Ollama is unavailable.
- No public share link or cloud LLM API required.

## Getting started (Windows CMD)

Install Python 3.11–3.13 and Ollama from https://ollama.com/download first.

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
ollama pull gemma3:270m
ollama list
python app.py
```

Ensure the Ollama desktop application or `ollama serve` is running. Open the local URL printed by Gradio and upload `data/sample.csv` to try the app. The sample is synthetic.

## Repository layout

```text
Automated_Analytical_Insights/
  app.py
  eda.py
  requirements.txt
  README.md
  .gitignore
  data/sample.csv
  notebooks/code.ipynb
  tests/test_eda.py
```

## Tests

```cmd
python -m unittest discover -s tests
```

## Limitations

V1 accepts standard comma-delimited CSV files readable by Pandas. It is not a universal file parser. Large datasets may exhaust memory. Imputation can distort distributions and correlations; the source file is unchanged. The model receives a truncated statistical report, not the full dataset, and can produce inaccurate insights. Verify all AI observations against the report. Charts are limited to the first 12 numeric columns; temporary chart files are stored locally. No production authentication or deployment is included.

## Roadmap

- V2: interactive column selection, categorical charts, downloadable reports and configurable preprocessing.
- V3: larger-model selection, additional structured formats and deployment hardening.

## Technology stack

Python · Pandas · Seaborn · Matplotlib · Gradio · Ollama · Gemma 3:270m
