import pandas as pd

def load_order_data(file_path):
    """Loads order data from Excel or CSV into a DataFrame."""
    if file_path.endswith('.xlsx'):
        df = pd.read_excel(file_path)
    else:
        df = pd.read_csv(file_path)
    required_cols = ['Customer Name', 'Item', 'Quantity', 'Unit Price']
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")
    return df
