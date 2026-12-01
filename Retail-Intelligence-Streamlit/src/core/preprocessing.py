from pathlib import Path

import numpy as np
import pandas as pd

from src.core.data_loader import load_data


BASE_DIR = Path(__file__).resolve().parents[2]
PROCESSED_DIR = BASE_DIR / "data" / "processed"

REQUIRED_COLUMNS = [
    "Row ID",
    "Order ID",
    "Customer ID",
    "Product ID",
    "Sales",
    "Profit",
    "Quantity",
    "Discount",
    "Shipping Cost",
    "Category",
    "Sub-Category",
    "Region",
    "Country",
    "Market",
    "Segment",
    "Year",
    "weeknum"
]


def preprocess_data(df):
    """Validate and transform retail transaction data."""

    df = df.copy()

    # Standardize column names
    df.columns = df.columns.str.strip()

    # Validate required columns
    missing = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    # Remove exact duplicate records
    df = df.drop_duplicates().reset_index(drop=True)

    # Clean text fields
    text_columns = df.select_dtypes(
        include=["object", "string"]
    ).columns

    for col in text_columns:
        df[col] = df[col].str.strip()

    # Validate numeric fields
    numeric_columns = [
        "Row ID",
        "Sales",
        "Profit",
        "Quantity",
        "Discount",
        "Shipping Cost",
        "Year",
        "weeknum"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        )

    # Check missing and invalid numeric values
    if not np.isfinite(
        df[numeric_columns].to_numpy(dtype=float)
    ).all():
        raise ValueError("Invalid numeric values detected.")

    # Validate required fields
    if df[REQUIRED_COLUMNS].isna().any().any():
        raise ValueError("Missing required values detected.")

    if df["Row ID"].duplicated().any():
        raise ValueError("Duplicate Row IDs detected.")

    if (df["Sales"] < 0).any():
        raise ValueError("Negative sales detected.")

    if (df["Quantity"] <= 0).any():
        raise ValueError("Invalid quantity detected.")

    if (df["Shipping Cost"] < 0).any():
        raise ValueError("Invalid shipping cost detected.")

    if not df["Discount"].between(0, 1).all():
        raise ValueError("Invalid discount detected.")

    if not df["weeknum"].between(1, 53).all():
        raise ValueError("Invalid week number detected.")

    # Validate whole-number fields
    for col in ["Row ID", "Quantity", "Year", "weeknum"]:
        if not (df[col] % 1 == 0).all():
            raise ValueError(f"Invalid integer values: {col}")

        df[col] = df[col].astype(int)

    # Remove unused or unreliable fields
    df = df.drop(
        columns=[
            "ji_lu-shu",
            "Order Date",
            "Ship Date",
            "Customer Name"
        ],
        errors="ignore"
    )

    # Standardize week column
    df = df.rename(columns={"weeknum": "Week"})

    # Create year-week analytical field
    df["Year_Week"] = (
        df["Year"].astype(str)
        + "-W"
        + df["Week"].astype(str).str.zfill(2)
    )

    # Calculate transaction-level profit margin
    df["Profit_Margin"] = (
        df["Profit"]
        .div(df["Sales"].replace(0, np.nan))
        .mul(100)
        .round(2)
    )

    # Classify profitability
    df["Profit_Status"] = np.select(
        [
            df["Profit"] > 0,
            df["Profit"] < 0
        ],
        [
            "Profitable",
            "Loss"
        ],
        default="Break-even"
    )

    # Calculate discount percentage
    df["Discount_Percentage"] = (
        df["Discount"] * 100
    ).round(2)

    return df


def save_processed_data(df):
    """Save the validated analytical dataset."""

    PROCESSED_DIR.mkdir(
        parents=True, exist_ok=True
    )

    output_path = (
        PROCESSED_DIR / "retail_processed.csv"
    )

    df.to_csv(output_path, index=False)

    return output_path


if __name__ == "__main__":

    raw_data = load_data()

    clean_data = preprocess_data(raw_data)

    output = save_processed_data(clean_data)

    print("\n" + "=" * 60)
    print("RETAIL INTELLIGENCE - PREPROCESSING")
    print("=" * 60)

    print("Original Records:", len(raw_data))
    print("Processed Records:", len(clean_data))
    print("Original Columns:", raw_data.shape[1])
    print("Processed Columns:", clean_data.shape[1])

    print("\nPROFITABILITY DISTRIBUTION")
    print(clean_data["Profit_Status"].value_counts())

    print("\nZERO SALES RECORDS")
    print((clean_data["Sales"] == 0).sum())

    print("\nYEAR-WISE RECORDS")
    print(clean_data["Year"].value_counts().sort_index())

    print("\nTOTAL SALES")
    print(f'{clean_data["Sales"].sum():,.2f}')

    print("\nTOTAL PROFIT")
    print(f'{clean_data["Profit"].sum():,.2f}')

    print("\nProcessed file:", output)

    print("\nPREPROCESSING COMPLETED SUCCESSFULLY")
    print("=" * 60)