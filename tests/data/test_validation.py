import pandas as pd
import pytest

from azy_llm.data.validation import validate_data


def test_valid_data():
    data = pd.DataFrame({
        "name": ["Aditya", "Rahul"],
        "age": [20, 21]
    })

    assert validate_data(data) is True


def test_empty_data():
    data = pd.DataFrame()

    with pytest.raises(ValueError):
        validate_data(data)


def test_duplicate_columns():
    data = pd.DataFrame(
        [[1, 2]],
        columns=["name", "name"]
    )

    with pytest.raises(ValueError):
        validate_data(data)