import pandas as pd

def load_data(file):
    """Load CSV or Excel file. `file` can be a path (str) or an uploaded file-like object (Streamlit)."""
    try:
        # Uploaded files from Streamlit have a 'name' attribute
        if hasattr(file, 'name'):
            name = file.name.lower()
            if name.endswith('.csv'):
                return pd.read_csv(file)
            elif name.endswith(('.xlsx', '.xls')):
                return pd.read_excel(file)
            else:
                raise ValueError('Unsupported file format. Upload CSV or Excel.')
        else:
            # assume file is a path string
            if str(file).endswith('.csv'):
                return pd.read_csv(file)
            elif str(file).endswith(('.xlsx', '.xls')):
                return pd.read_excel(file)
            else:
                raise ValueError('Unsupported file format.')
    except Exception as e:
        raise