from pathlib import Path
import pandas as pd


# Project directory configuration
BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data" / "raw"


def load_data(file_path=None):
    """Load the retail dataset into a Pandas DataFrame."""

    if file_path is None:
        csv_files = sorted(DATA_DIR.glob("*.csv"))

        if not csv_files:
            raise FileNotFoundError(
                "No CSV file found in data/raw."
            )

        if len(csv_files) > 1:
            raise ValueError(
                "Multiple CSV files found. Specify a dataset."
            )

        file_path = csv_files[0]

    file_path = Path(file_path)

    try:
        df = pd.read_csv(file_path, encoding="utf-8-sig")

    except UnicodeDecodeError:
        df = pd.read_csv(file_path, encoding="cp1252")

    return df


def inspect_data(df):
    """Display the initial dataset quality and structure."""

    print("\n" + "=" * 60)
    print("RETAIL INTELLIGENCE - DATASET INSPECTION")
    print("=" * 60)

    print("\nTotal Records:", df.shape[0])
    print("Total Columns:", df.shape[1])

    print("\nCOLUMN NAMES")
    print(df.columns.tolist())

    print("\nFIRST FIVE RECORDS")
    print(df.head().to_string(index=False))

    print("\nDATA TYPES")
    print(df.dtypes)

    print("\nMISSING VALUES")
    print(df.isnull().sum())

    print("\nDUPLICATE RECORDS")
    print(df.duplicated().sum())

    print("\nSTATISTICAL SUMMARY")
    print(df.describe(include="all").to_string())

    print("\n" + "=" * 60)
    print("DATASET INSPECTION COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    dataset = load_data()
    inspect_data(dataset)