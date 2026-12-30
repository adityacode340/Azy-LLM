import pandas as pd


def validate_data(data: pd.DataFrame) -> bool:
    """
    Check whether the dataset is valid.
    """

    if data.empty:
        raise ValueError("Dataset is empty.")

    if data.columns.duplicated().any():
        raise ValueError("Dataset contains duplicate column names.")

    return True