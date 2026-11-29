from pathlib import Path
from uuid import uuid4

from src.core.analytics import annual_performance


BASE_DIR = Path(__file__).resolve().parents[2]

REPORT_DIR = BASE_DIR / "reports" / "exports"


def export_filtered_data(df):
    """Export filtered transaction data."""

    REPORT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    output = REPORT_DIR / (
        f"retail_filtered_{uuid4().hex[:12]}.csv"
    )

    df.to_csv(output, index=False)

    return str(output)


def export_annual_report(df):
    """Export annual business performance."""

    REPORT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    report = annual_performance(df)

    output = REPORT_DIR / (
        f"annual_performance_{uuid4().hex[:12]}.csv"
    )

    report.to_csv(output, index=False)

    return str(output)