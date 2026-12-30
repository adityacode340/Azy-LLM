import pandas as pd
import pytest

from azy_llm.data.loader import load_csv


def test_load_csv(tmp_path):
    # Create a temporary CSV file
    file_path = tmp_path / "sample.csv"
    file_path.write_text("name,age\nAditya,20\nRahul,21\n")

    # Load the CSV file
    data = load_csv(str(file_path))

    # Verify the result
    assert isinstance(data, pd.DataFrame)
    assert len(data) == 2
    assert list(data.columns) == ["name", "age"]


def test_load_missing_file():
    with pytest.raises(FileNotFoundError):
        load_csv("missing_file.csv")