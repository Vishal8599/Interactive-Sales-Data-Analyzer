import pandas as pd

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    # Work on a copy
    df = df.copy()

    # Strip column names
    df.columns = [c.strip() for c in df.columns]

    # Drop exact duplicate rows
    df = df.drop_duplicates()

    # Drop rows that are completely empty
    df = df.dropna(how='all')

    # Fill numeric columns with mean, object columns with 'Unknown'
    num_cols = df.select_dtypes(include=['number']).columns
    obj_cols = df.select_dtypes(include=['object', 'category']).columns

    for c in num_cols:
        try:
            df[c] = pd.to_numeric(df[c], errors='coerce')
            mean_val = df[c].mean()
            if pd.notna(mean_val):
                df[c] = df[c].fillna(mean_val)
        except Exception:
            pass

    for c in obj_cols:
        df[c] = df[c].fillna('Unknown')

    # Ensure Date column is datetime if present
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

    return df