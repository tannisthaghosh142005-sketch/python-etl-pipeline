import pandas as pd
import pytest

from src.validate import validate_schema
from src.transform import clean_data


def sample_raw_data():
    return pd.DataFrame({
        "InvoiceNo": ["A1", "A2"],
        "StockCode": ["S1", "S2"],
        "Description": ["Item1", "Item2"],
        "Quantity": [1, -2],
        "InvoiceDate": ["2011-01-01", "2011-01-02"],
        "UnitPrice": [10.0, 20.0],
        "CustomerID": [12345, None],
        "Country": ["UK", "UK"]
    })


def test_schema_validation_passes():
    df = sample_raw_data()
    validated = validate_schema(df)
    assert validated is not None


def test_cleaning_removes_invalid_rows():
    df = sample_raw_data()
    cleaned = clean_data(df)

    # Only valid row should remain
    assert len(cleaned) == 1


def test_no_negative_values_after_cleaning():
    df = sample_raw_data()
    cleaned = clean_data(df)

    assert (cleaned["Quantity"] > 0).all()
    assert (cleaned["UnitPrice"] > 0).all()
