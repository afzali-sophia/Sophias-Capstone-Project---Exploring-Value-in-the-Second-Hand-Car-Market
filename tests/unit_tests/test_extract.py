import os
import pandas as pd
from src.extract.extract import extract_data


# Test 1: Check return type

# This test checks that extract_data() returns a pandas DataFrame
def test_extract_returns_dataframe():
    """Test that extract_data returns a pandas DataFrame."""
    df = extract_data()
    assert isinstance(
        df, pd.DataFrame
    ), "extract_data() should return a DataFrame"


# Test 2: Check that the raw CSV file exists

# This confirms that the file we're trying to extract actually exists
def test_extract_file_exists():
    """Test that the raw CSV file exists."""
    file_path = os.path.join("data", "raw", "vehicles_messy.csv")
    assert os.path.exists(file_path), f"File not found at {file_path}"


# Test 3: Check that extracted DataFrame is not empty

# This ensures the function doesn't return an empty result
def test_extract_not_empty():
    """Test that the extracted DataFrame is not empty."""
    df = extract_data()
    assert not df.empty, "Extracted DataFrame is empty"


# Test 4: Check that expected columns are present

# This test ensures the extracted DataFrame has all the expected raw columns
def test_extract_expected_columns():
    """Test that the extracted DataFrame contains expected raw columns."""
    df = extract_data()

    expected_columns = {
        "id",
        "url",
        "region",
        "region_url",
        "price",
        "year",
        "manufacturer",
        "model",
        "condition",
        "cylinders",
        "fuel",
        "odometer",
        "title_status",
        "transmission",
        "VIN",
        "drive",
        "size",
        "type",
        "paint_color",
        "image_url",
        "description",
        "county",
        "state",
        "lat",
        "long",
        "posting_date",
    }

    # If any expected columns are missing, the test will fail
    missing = expected_columns.difference(df.columns)
    assert not missing, f"Missing expected columns in RAW extract: {missing}"
