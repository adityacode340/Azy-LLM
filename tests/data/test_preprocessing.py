import pandas as pd

from azy_llm.data.preprocessing import preprocess_data


def test_remove_duplicates():
    data = pd.DataFrame({
        "name": ["Aditya", "Rahul", "Aditya"],
        "age": [20, 21, 20]
    })

    result = preprocess_data(data)

    assert len(result) == 2


def test_remove_missing_values():
    data = pd.DataFrame({
        "name": ["Aditya", None, "Rahul"],
        "age": [20, 21, 22]
    })

    result = preprocess_data(data)

    assert len(result) == 2
    assert result.isnull().sum().sum() == 0