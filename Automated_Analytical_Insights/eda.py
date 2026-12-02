"""Dataset profiling and preprocessing."""
import pandas as pd


def profile(path):
    df = pd.read_csv(path)
    if df.empty:
        raise ValueError('CSV contains no data rows.')
    before = df.isna().sum()
    duplicates = int(df.duplicated().sum())
    clean = df.copy()
    for col in clean.columns:
        s = clean[col]
        if not s.isna().any() or s.dropna().empty:
            continue
        if pd.api.types.is_numeric_dtype(s) and not pd.api.types.is_bool_dtype(s):
            clean[col] = s.fillna(s.median())
        else:
            clean[col] = s.fillna(s.mode().iloc[0])
    quality = pd.DataFrame({'dtype': df.dtypes.astype(str), 'missing_before': before, 'missing_after': clean.isna().sum()})
    summary = clean.describe(include='all').to_string()
    report = f'Rows: {len(df)} | Columns: {len(df.columns)} | Duplicate rows: {duplicates}\n\nData quality:\n{quality.to_string()}\n\nSummary after imputation:\n{summary}'
    return df, clean, report
