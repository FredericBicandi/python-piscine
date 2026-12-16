import pandas as pd


def load(path: str) -> pd.DataFrame:
    """Load a CSV file into a pandas DataFrame."""

    try:
        file = pd.read_csv(path)
        print(f"Loading dataset of dimensions {file.shape}")
    except Exception as e:
        print(f"Error loading file {e}")
    return file
