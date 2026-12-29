import pandas as pd


def preprocess_data(data: pd.DataFrame) -> pd.DataFrame:
    """
    Remove duplicate rows and handle missing values.
    """

    data = data.copy()

    data = data.drop_duplicates()

    data = data.dropna()

    return data