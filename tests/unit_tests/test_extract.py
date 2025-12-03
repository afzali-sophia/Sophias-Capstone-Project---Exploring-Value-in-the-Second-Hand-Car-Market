import os
import pandas as pd
from src.extract.extract import extract_data


# To confirm that function returns pandas dataframe
def test_extract_returns_dataframe():
    """Test that extract_data returns a pandas DataFrame."""
    df = extract_data()
    assert isinstance(
        df, pd.DataFrame
    ), "extract_data() should return a DataFrame"


# To check if csv file exists where its supposed to
def test_extract_file_exists():
    """Test that the raw CSV file exists."""
    file_path = os.path.join("data", "raw", "vehicles_messy.csv")
    assert os.path.exists(file_path), f"File not found at {file_path}"


# Make sure dataframe is not empty
def test_extract_not_empty():
    """Test that the extracted DataFrame is not empty."""
    df = extract_data()
    assert not df.empty, "Extracted DataFrame is empty"


# Make sure we've received all columns
def test_extract_expected_columns():
    """Test that the extracted DataFrame contains expected columns."""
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
    missing = expected_columns.difference(df.columns)
    assert not missing, f"Missing expected columns: {missing}"
